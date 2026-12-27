import numpy as np
from sklearn.neighbors import KDTree

from .neighbors import EPS, query_neighbors, reliability

MULTIPLIER = 64.0


def numerical_scale(X):
    centered = X - X.mean(axis=0)
    return float(np.max(np.linalg.norm(centered, axis=1)))


class RankNeighborhoods:
    def __init__(self, X, max_rank, tree=None):
        self.X = np.asarray(X, dtype=np.float64)
        self.tree = KDTree(self.X) if tree is None else tree
        self.scale = numerical_scale(self.X)
        q = min(len(X), int(max_rank) + 2)
        distances, indices = self.tree.query(self.X, k=q)
        rows, values = [], []
        for i, (ds, ns) in enumerate(zip(distances, indices)):
            other = ns != i
            rows.append(ns[other].astype(np.int64))
            values.append(ds[other])
        self.indices, self.distances = rows, values

    def row(self, i, rank):
        rank = min(len(self.X) - 1, max(1, int(rank)))
        distances, indices = self.distances[i], self.indices[i]
        assert len(distances) >= rank
        boundary = float(distances[rank - 1])
        tolerance = MULTIPLIER * np.finfo(np.float64).eps * max(self.scale, boundary)
        upper = np.nextafter(boundary + tolerance, np.inf)
        stop = int(np.searchsorted(distances, upper, side="right"))
        if stop == len(distances) and len(distances) < len(self.X) - 1:
            indices = self.tree.query_radius(self.X[i : i + 1], r=upper)[0]
            indices = indices[indices != i]
            actual = np.linalg.norm(self.X[indices] - self.X[i], axis=1)
            indices = indices[actual <= upper]
        else:
            indices = indices[:stop]
        assert len(indices) >= rank and i not in indices
        return np.sort(indices).astype(np.int64)

    def rows(self, ranks):
        ranks = np.broadcast_to(np.asarray(ranks, int), (len(self.X),))
        return [self.row(i, rank) for i, rank in enumerate(ranks)]


def opposed(X, i, neighbors, limit):
    if len(neighbors) < 2:
        return False
    vectors = X[np.asarray(sorted(neighbors), int)] - X[i]
    lengths = np.linalg.norm(vectors, axis=1)
    vectors = vectors[lengths > EPS] / lengths[lengths > EPS, None]
    if len(vectors) < 2:
        return False
    cosines = vectors @ vectors.T
    return bool(np.any(cosines[np.triu_indices(len(vectors), 1)] <= limit))


def local_geometry(centered, weights, query):
    tau = 1e-10
    ridge = 0.1
    ambient = centered.shape[1]
    weighted = np.sqrt(weights)[:, None] * centered
    if not np.any(weighted):
        values = np.empty(0, dtype=np.float64)
        basis = np.empty((0, ambient), dtype=np.float64)
    else:
        _, singular, basis = np.linalg.svd(weighted, full_matrices=False)
        values = singular * singular
        if not np.isfinite(values).all():
            raise FloatingPointError("Nonfinite covariance spectrum")
    eigenvalues = np.zeros(ambient, dtype=np.float64)
    if len(values):
        eigenvalues[-len(values) :] = values[::-1]
    largest = float(eigenvalues[-1])
    positive = eigenvalues > tau * largest
    kept = np.where(positive, eigenvalues, 0.0)
    total = float(kept.sum())
    squares = float((kept * kept).sum())
    effective_dimension = total * total / squares if squares > 0.0 else 1.0
    if query is None or not total or effective_dimension > 1.25 + EPS:
        return effective_dimension, False
    scale = total / effective_dimension
    floor = ridge * largest
    isotropic = scale / floor if floor > 0.0 else 1.0
    regularized = np.maximum(values, floor)
    ratios = np.divide(
        scale, regularized, out=np.ones_like(regularized), where=regularized > 0.0
    )
    correction = ratios - isotropic

    def residual(vectors):
        projection = vectors @ basis.T
        values = (projection * projection) @ correction
        values += isotropic * np.einsum("mi,mi->m", vectors, vectors)
        return values / scale

    fence = np.quantile(residual(centered)[weights > 0], 0.95)
    return effective_dimension, residual(query[None, :])[0] <= fence + EPS


def dimensions_and_fit(X, r, incoming, mask):
    n = len(X)
    confidence = reliability(incoming)
    ranks = sorted({min(n - 1, max(3, int(r * factor))) for factor in (1, 2)})
    ranked = RankNeighborhoods(X, max(ranks))
    closed = [ranked.rows(rank) for rank in ranks]
    width = max(len(row) for rows in closed for row in rows)
    dimensions = np.empty((len(ranks), n), float)
    fit = np.zeros(n, bool)
    for j, rows in enumerate(closed):
        ns = np.broadcast_to(np.arange(n)[:, None], (n, width)).copy()
        valid = np.zeros((n, width), dtype=bool)
        for i, row in enumerate(rows):
            ns[i, : len(row)] = row
            valid[i, : len(row)] = True
        weights = confidence[ns] * valid
        sums = weights.sum(axis=1, keepdims=True)
        weights = weights / sums
        for i in range(n):
            points = X[ns[i]]
            mean = np.einsum("nk,nkd->nd", weights[i : i + 1], points[None, :, :])[0]
            test = j == len(ranks) - 1 and mask[i] and incoming[i] >= 2
            query = X[i] - mean if test else None
            dimensions[j, i], fit[i] = local_geometry(points - mean, weights[i], query)
    return dimensions[[0, -1]], fit


def stable_anchors(groups, dimensions, retained, minimum):
    for group in groups:
        ids = np.asarray(sorted(group), int)
        ids = ids[retained[ids]]
        if len(ids) >= minimum and np.all(
            np.median(dimensions[:, ids], axis=1) <= 1.25 + EPS
        ):
            return True
    return False


def continuity(X, tree, r, neighbors, density, groups, dimensions, mask, fit):
    n = len(X)
    candidates = np.flatnonzero(fit)
    restored = np.zeros(n, bool)
    if not len(candidates):
        return restored
    supported = np.zeros(n, bool)
    minimum = max(3, r + 1)
    for group in groups:
        ids = np.asarray(sorted(group), int)
        anchors = ids[~mask[ids]]
        if len(anchors) < minimum or np.median(dimensions[-1, anchors]) > 1.25 + EPS:
            continue
        points = X[ids]
        s = np.linalg.svd(points - points.mean(axis=0), compute_uv=False)
        if s[0] > EPS and (len(s) == 1 or s[1] / s[0] <= 0.2 + EPS):
            supported[ids] = True
    if not supported.any():
        return restored
    ranks = sorted({min(n - 1, r * factor) for factor in (1, 2, 4, 8)})
    ranked = np.asarray(query_neighbors(X, tree, max(ranks))[0], int)
    for i in candidates:
        ns = [j for j in neighbors[i] if supported[j]]
        if opposed(X, i, ns, -0.5 + EPS):
            restored[i] = all(
                density[i] / max(np.median(density[ranked[i, :k]]), np.finfo(float).tiny)
                >= 0.5 - EPS
                for k in ranks
            )
    return restored
