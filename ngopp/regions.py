import heapq
import itertools

import numpy as np


class Union:
    def __init__(self, n):
        self.p = list(range(n))
        self.size = [1] * n

    def root(self, i):
        p = self.p
        while p[i] != i:
            p[i] = p[p[i]]
            i = p[i]
        return i

    def merge(self, x, y):
        a, b = self.root(x), self.root(y)
        if a == b:
            return a, None
        if self.size[a] < self.size[b] or (self.size[a] == self.size[b] and a > b):
            a, b = b, a
        self.p[b] = a
        self.size[a] += self.size[b]
        return a, b


def affinities(X, neighbors):
    n = len(X)
    src = np.repeat(np.arange(n, dtype=np.int64), list(map(len, neighbors)))
    idx = np.asarray([j for row in neighbors for j in sorted(row)], np.int64)
    a = np.minimum(src, idx)
    b = np.maximum(src, idx)
    key, count = np.unique(a * n + b, return_counts=True)
    assert count.min() >= 1 and count.max() <= 2 and len(np.unique(src * n + idx)) == len(idx)
    pairs = np.column_stack([key // n, key % n])
    lengths = np.empty(len(key))
    chunk = max(1, 500000 // X.shape[1])
    for j in range(0, len(pairs), chunk):
        ix = slice(j, j + chunk)
        lengths[ix] = np.linalg.norm(X[pairs[ix, 0]] - X[pairs[ix, 1]], axis=1)
    pos = lengths > 0
    deg = np.bincount(pairs[pos].ravel(), minlength=n)
    mu = np.bincount(pairs.ravel(), weights=np.repeat(lengths, 2), minlength=n) / np.maximum(
        deg, 1
    )
    mu[deg == 0] = np.median(mu[deg > 0]) if (deg > 0).any() else 1.0
    h = 1.0 / (1.0 + (lengths / (np.sqrt(mu[pairs[:, 0]] * mu[pairs[:, 1]]) + 1.0e-12)) ** 2)
    assert (h > 0).all() and (h <= 1).all()
    return pairs, count == 2, h


def protected_regions(X, neighbors, deferred):
    n = len(X)
    pairs, mutual, h = affinities(X, neighbors)
    u = Union(n)
    mem = {int(i): [int(i)] for i in np.flatnonzero(deferred)}
    heaps = {i: [] for i in mem}
    edges = []
    for (i, j), m, w in zip(pairs.tolist(), mutual.tolist(), h.tolist()):
        if i in heaps:
            heaps[i].append((-w, j))
        if j in heaps:
            heaps[j].append((-w, i))
        if m and i in heaps and j in heaps:
            edges.append((w, i, j))
    for heap in heaps.values():
        heapq.heapify(heap)
    edges.sort(key=lambda x: -x[0])
    weakest = [float("inf")] * n
    second = weakest.copy()
    protected = np.zeros(n, bool)
    for w, same in itertools.groupby(edges, key=lambda x: x[0]):
        changed = set()
        for _, i, j in same:
            a, b = u.merge(i, j)
            if b is None:
                continue
            second[a] = min(weakest[a], weakest[b])
            weakest[a] = w
            mem[a].extend(mem.pop(b))
            for tup in heaps.pop(b):
                heapq.heappush(heaps[a], tup)
            changed.add(a)
        for r in sorted({u.root(i) for i in changed}):
            ids = mem[r]
            if len(ids) < 3:
                continue
            heap = heaps[r]
            while heap and u.root(heap[0][1]) == r:
                heapq.heappop(heap)
            external = -heap[0][0] if heap else 0.0
            internal, previous = weakest[r], second[r]
            assert 0 < internal == w <= previous <= 1
            if internal > external and internal * internal > previous * external:
                protected[np.asarray(ids, np.int64)] = True
    return protected
