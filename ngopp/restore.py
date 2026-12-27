import heapq

import numpy as np
from sklearn.neighbors import KDTree

from .neighbors import EPS, local_scales, reverse_neighbors


def fill_remaining(X, active, labels):
    low = np.flatnonzero(labels < 0)
    if not len(low):
        return
    tree = KDTree(X[active])
    distances, indices = tree.query(X[low], k=2)
    selected = active[indices[:, 0]]
    tied = np.flatnonzero(
        np.isclose(distances[:, 0], distances[:, 1], rtol=1e-12, atol=1e-12)
    )
    for row in tied:
        point = int(low[row])
        radius = float(distances[row, 0]) + max(1e-12, float(distances[row, 0]) * 1e-12)
        candidates = active[tree.query_radius(X[point : point + 1], r=radius)[0]]
        selected[row] = min(
            map(int, candidates), key=lambda j: (float(np.linalg.norm(X[point] - X[j])), j)
        )
    labels[low] = labels[selected]


def local_support(known, distances):
    valid = known >= 0
    if not valid.any():
        return None
    groups, inv = np.unique(known[valid], return_inverse=True)
    counts = np.bincount(inv, minlength=len(groups))
    sums = np.bincount(inv, weights=distances[valid], minlength=len(groups))
    scores = counts / len(known) * np.exp(-sums / counts)
    best = int(np.argmax(scores))
    top = float(scores[best])
    if top <= 0 or np.count_nonzero(np.isclose(scores, top, rtol=1e-12, atol=1e-15)) != 1:
        return None
    return top, int(groups[best])


def restore(X, active, fixed, neighbors):
    if len(active) == len(X):
        return fixed
    labels = np.full(len(X), -1, np.int64)
    labels[active] = fixed
    reverse = reverse_neighbors(neighbors)
    ordered = (sorted({i} | ns | reverse[i]) for i, ns in enumerate(neighbors))
    gamma = [set(indices) for indices in ordered]
    scales = local_scales(X, gamma)
    rows = {}
    queue = []
    versions = np.zeros(len(X), np.int64)

    def update(i):
        versions[i] += 1
        js, distances = rows[i]
        decision = local_support(labels[js], distances)
        if decision is not None:
            score, winner = decision
            heapq.heappush(queue, (-score, i, int(versions[i]), winner))

    for point in np.flatnonzero(labels < 0):
        i = int(point)
        js = np.asarray(sorted(neighbors[i]), int)
        raw = np.linalg.norm(X[js] - X[i], axis=1)
        distances = raw / (np.sqrt(scales[i] * scales[js]) + EPS)
        rows[i] = (js, distances)
        update(i)
    while queue:
        _, i, version, winner = heapq.heappop(queue)
        if labels[i] >= 0 or version != versions[i]:
            continue
        labels[i] = winner
        for host in sorted(reverse[i]):
            if labels[host] < 0:
                update(host)
    fill_remaining(X, active, labels)
    return labels
