import numpy as np
from sklearn.neighbors import KDTree

from .neighbors import (
    EPS,
    components,
    local_scales,
    natural_neighbors,
    neighbor_sets,
    query_neighbors,
    reverse_neighbors,
)


def prefix_length(adjacency, i, candidates, size):
    available = size - 2
    best = total = length = 0
    for k, j in enumerate(candidates, 1):
        left = adjacency[i] - {i, j}
        right = adjacency[j] - {i, j}
        total += len(left & right) * available - len(left) * len(right)
        if total > best:
            best = total
            length = k
    return length


def expand(X, nn, rnn, rank):
    adjacency, _, gamma = neighbor_sets(nn, rnn)
    ids, groups = components(adjacency)
    selected = [set(row) for row in nn]
    changed = False
    for group in groups:
        cap = min(2 * rank, len(group) - 1)
        if cap <= rank:
            continue
        points = np.asarray(sorted(group), np.int64)
        current = X[points]
        query, _ = query_neighbors(current, KDTree(current), cap)
        for point, row in zip(points, query):
            i = int(point)
            order = list(map(int, points[row]))
            old = frozenset(nn[i])
            candidates = [j for j in order if j not in old][: cap - rank]
            length = prefix_length(adjacency, i, candidates, len(group))
            if length:
                changed = True
                target = rank + length
                retained = set(order[:target])
                if not old <= retained:
                    retained = set(old)
                    retained.update(candidates[:length])
                selected[i] = retained
    if changed:
        adjacency, _, gamma = neighbor_sets(selected, reverse_neighbors(selected))
    return ids, adjacency, gamma


def endpoint_weights(n, pairs, affinity):
    incident = [[] for _ in range(n)]
    for edge, (i, j) in enumerate(pairs):
        incident[i].append(edge)
        incident[j].append(edge)
    ranks = np.zeros((len(pairs), 2), float)
    for node, edges in enumerate(incident):
        if not edges:
            continue
        values = affinity[edges]
        ordered = np.sort(values)
        left = np.searchsorted(ordered, values, side="left")
        right = np.searchsorted(ordered, values, side="right")
        rows = np.asarray(edges, np.int64)
        columns = np.where(pairs[rows, 0] == node, 0, 1)
        ranks[rows, columns] = (left + 0.5 * (right - left)) / len(values)
    return np.sqrt(ranks[:, 0] * ranks[:, 1])


def weighted_graph(X, full_rank, allow, wide):
    base_rank, nn, rnn, _, tree = natural_neighbors(X)
    rank = max(base_rank, full_rank) if allow else base_rank
    rank = min(len(X) - 1, rank)
    if wide:
        rank = min(len(X) - 1, 3 * rank)
    if rank != base_rank:
        nn = [set(row) for row in query_neighbors(X, tree, rank)[0]]
        rnn = reverse_neighbors(nn)
    ids, adjacency, gamma = expand(X, nn, rnn, rank)
    pairs = np.asarray(
        [(i, j) for i, ns in enumerate(adjacency) for j in sorted(ns) if i < j], np.int64
    ).reshape(-1, 2)
    mu = local_scales(X, gamma)
    affinity = np.empty(len(pairs), np.float64)
    block = min(4096, max(1, 500000 // X.shape[1]))
    for start in range(0, len(pairs), block):
        sl = slice(start, start + block)
        i, j = pairs[sl].T
        dist = np.linalg.norm(X[i] - X[j], axis=1)
        t = dist / (np.sqrt(mu[i] * mu[j]) + EPS)
        affinity[sl] = 1 / (1 + t * t)
    if not np.isfinite(affinity).all() or (affinity <= 0).any():
        raise ValueError("Nonfinite or zero affinity. Check the feature magnitudes.")
    weights = endpoint_weights(len(X), pairs, affinity)
    for cid in np.unique(ids):
        use = ids[pairs[:, 0]] == cid
        maximum = float(np.max(weights[use], initial=0.0))
        if maximum > 0:
            weights[use] /= maximum
    return ids, pairs, weights
