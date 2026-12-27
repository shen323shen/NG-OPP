import math
from collections import deque

import numpy as np
from sklearn.neighbors import KDTree

EPS = 1e-12


def safe_set(values):
    return {int(v) for v in values if v is not None}


def euclidean_distance(data, i, j):
    return float(np.linalg.norm(data[i] - data[j]))


def query_neighbors(data, tree, k_neighbors):
    n = len(data)
    k_query = min(n, k_neighbors + 1)
    (distances, indices) = tree.query(data, k=k_query)
    knn_indices = []
    knn_distances = []
    for i in range(n):
        row_idx = []
        row_dist = []
        for d, j in zip(distances[i], indices[i]):
            j = int(j)
            if j == i:
                continue
            row_idx.append(j)
            row_dist.append(float(d))
            if len(row_idx) >= k_neighbors:
                break
        knn_indices.append(row_idx)
        knn_distances.append(row_dist)
    return (knn_indices, knn_distances)


def natural_neighbors(data):
    data = np.asarray(data, dtype=float)
    n = len(data)
    tree = KDTree(data)
    if n <= 1:
        return (
            0,
            [set() for _ in range(n)],
            [set() for _ in range(n)],
            np.zeros(n, dtype=int),
            tree,
        )
    kmax = min(n - 1, max(8, int(math.sqrt(n) * 4)))
    (knn_indices, _) = query_neighbors(data, tree, kmax)
    NN = [set() for _ in range(n)]
    RNN = [set() for _ in range(n)]
    zero_history = []
    r = 0
    while True:
        r += 1
        if r > kmax:
            if kmax >= n - 1:
                break
            kmax = min(n - 1, kmax * 2)
            (knn_indices, _) = query_neighbors(data, tree, kmax)
        for i in range(n):
            if r - 1 < len(knn_indices[i]):
                j = int(knn_indices[i][r - 1])
                NN[i].add(j)
                RNN[j].add(i)
        nb = np.asarray([len(RNN[i]) for i in range(n)], dtype=int)
        zero_count = int(np.sum(nb == 0))
        if zero_count == 0:
            break
        zero_history.append(zero_count)
        if (
            len(zero_history) >= 3
            and zero_history[-1] == zero_history[-2] == zero_history[-3]
        ):
            break
        if r >= n - 1:
            break
    nb = np.asarray([len(RNN[i]) for i in range(n)], dtype=int)
    return (r, NN, RNN, nb, tree)


def neighbor_sets(NN, RNN):
    n = len(NN)
    M = []
    S = []
    gamma = []
    for i in range(n):
        nn_i = safe_set(NN[i])
        rnn_i = safe_set(RNN[i])
        m_i = nn_i | rnn_i
        s_i = nn_i & rnn_i
        M.append(m_i)
        S.append(s_i)
        gamma.append({i} | m_i)
    return (M, S, gamma)


def reliability(nb, eps=EPS):
    nb = np.asarray(nb, dtype=float)
    nb_log = np.log1p(nb)
    max_v = np.max(nb_log)
    if max_v <= eps:
        return np.ones_like(nb_log)
    normalized = nb_log / (max_v + eps)
    return np.maximum(normalized, eps)


def local_scales(data, gamma, eps=EPS):
    n = len(data)
    local_scale = np.zeros(n, dtype=float)
    all_scales = []
    for i in range(n):
        dists = []
        for u in gamma[i]:
            u = int(u)
            if u == i:
                continue
            d = euclidean_distance(data, i, u)
            if d > eps:
                dists.append(d)
        if len(dists) > 0:
            local_scale[i] = float(np.mean(dists))
            all_scales.append(local_scale[i])
        else:
            local_scale[i] = 0.0
    if len(all_scales) > 0:
        fallback = float(np.median(all_scales))
    else:
        fallback = 1.0
    fallback = max(fallback, eps)
    local_scale[local_scale <= eps] = fallback
    return local_scale


def components(M):
    n = len(M)
    undirected = [set() for _ in range(n)]
    for i in range(n):
        for j in M[i]:
            j = int(j)
            if i == j:
                continue
            undirected[i].add(j)
            undirected[j].add(i)
    component_ids = np.full(n, -1, dtype=int)
    groups = []
    comp_id = 0
    for start in range(n):
        if component_ids[start] != -1:
            continue
        q = deque([start])
        component_ids[start] = comp_id
        comp = {start}
        while q:
            i = q.popleft()
            for j in undirected[i]:
                if component_ids[j] == -1:
                    component_ids[j] = comp_id
                    comp.add(j)
                    q.append(j)
        groups.append(comp)
        comp_id += 1
    return (component_ids, groups)


def reverse_neighbors(outgoing):
    incoming = [set() for _ in outgoing]
    for i, row in enumerate(outgoing):
        for j in row:
            incoming[j].add(i)
    return incoming
