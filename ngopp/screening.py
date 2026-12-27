from collections import Counter

import numpy as np

from .geometry import continuity, dimensions_and_fit, opposed, stable_anchors
from .neighbors import EPS, components, local_scales, natural_neighbors, neighbor_sets
from .regions import protected_regions


def estimate_density(data, tree, N):
    data = np.asarray(data, dtype=float)
    n = len(data)
    N = int(max(1, min(N, n - 1)))
    density = np.zeros(n, dtype=float)
    for i in range(n):
        dist, _ = tree.query([data[i]], k=N + 1)
        dist_list = dist[0][1:]
        dist_sum = np.sum(dist_list)
        if dist_sum <= EPS:
            density[i] = 100000000.0
        else:
            density[i] = N / (dist_sum + EPS)
    return density


def segment_variance(diff1, scale):
    diff1 = list(diff1)
    if len(diff1) == 0:
        return np.asarray([0.0])
    diff1.append(diff1[-1])
    step = max(1, len(diff1) // scale)
    var = []
    for i in range(scale):
        start = i * step
        end = min((i + 1) * step, len(diff1))
        if start >= len(diff1):
            var.append(0.0)
        else:
            temp_diff1 = diff1[start:end]
            var.append(float(np.var(temp_diff1)))
    return np.asarray(var, dtype=float)


def density_percentage(var, scale):
    if len(var) == 0:
        return 0
    standard = scale // 2
    var = list(var[:standard])
    if len(var) == 0:
        return 0
    if max(var) <= EPS:
        return 0
    max_index = int(np.argmax(var))
    var_range = max(var) - var[-1]
    k = max(1, standard - max_index)
    over = []
    for i in range(1, k + 1):
        step_value = var_range / k * i
        p = 0
        for j in range(standard - 1, max_index - 1, -1):
            if step_value > var[j]:
                p += 1
            else:
                break
        over.append(p)
    if len(over) == 0:
        return 0
    enhance = []
    enhance.append(over[0])
    for i in range(1, len(over)):
        if over[i] == 0 or over[i - 1] == 0:
            enhance.append(1.0)
        else:
            enhance.append(over[i] / (over[i - 1] + EPS))
    a = int(np.argmax(enhance))
    alpha = standard - over[a]
    if max_index != 0:
        alpha -= 1
    alpha = max(0, alpha)
    if scale == 100:
        return int(alpha)
    else:
        return int(alpha * 10)


def low_density(density):
    n = len(density)
    candidates = np.zeros(n, bool)
    if n > 5:
        scale = 100 if n >= 500 else 10
        variance = segment_variance(np.diff(np.sort(density)), scale)
        fraction = density_percentage(variance, scale)
        count = int(n * fraction / 100)
        candidates[np.argsort(density)[:count]] = True
    return candidates


def low_indegree(nb):
    n = len(nb)
    quota = int(0.3 * n)
    positive = nb[nb > 0]
    cutoff = max(1, int(np.percentile(positive, 15))) if len(positive) else 0
    candidates = nb <= cutoff
    boundary = np.zeros(n, bool)
    if n <= 5:
        return boundary, boundary
    if int(candidates.sum()) <= quota:
        return candidates, boundary
    cut = int(np.partition(nb[candidates], quota - 1)[quota - 1])
    lower = candidates & (nb < cut)
    ties = candidates & (nb == cut)
    if int(ties.sum()) <= quota - int(lower.sum()):
        return lower | ties, boundary
    return lower, ties if int(ties.sum()) >= quota else boundary


def induced(graph, mask):
    ids = set(map(int, np.flatnonzero(mask)))
    return [row & ids if mask[i] else set() for i, row in enumerate(graph)]


def group_filter(X, candidate, short, relative, r):
    minimum = max(3, r + 1)
    ids, outside = components(induced(short, ~candidate))
    anchors = {cid for cid, points in enumerate(outside) if len(points) >= minimum}
    protect = np.zeros(len(X), bool)
    two = np.zeros(len(X), bool)
    for i in np.flatnonzero(candidate):
        if relative[i] >= 0.5:
            two[i] = opposed(X, i, short[i], -0.5)
    for mask in (candidate, two):
        _, groups = components(induced(short, mask))
        for group in groups:
            if len(group) < minimum:
                continue
            points = np.asarray(sorted(group), int)
            if mask is candidate:
                ratios = [len(short[i] & group) / max(1, len(short[i])) for i in points]
                if np.median(ratios) < 0.6 or np.median(relative[points]) < 0.5:
                    continue
            contacts = Counter(
                int(ids[j])
                for i in points
                for j in short[i]
                if not candidate[j] and ids[j] in anchors
            )
            if sum(count >= 2 for count in contacts.values()) <= 1:
                protect[points] = True
    return candidate & ~protect


def screen(X):
    r, nn, rnn, nb, tree = natural_neighbors(X)
    _, mutual, gamma = neighbor_sets(nn, rnn)
    density = estimate_density(X, tree, (r + int(np.max(nb))) // 2)
    log_rho = np.log(np.maximum(density, np.finfo(float).tiny))
    peer = np.asarray([np.median(log_rho[list(ns)]) for ns in nn])
    relative = np.exp(np.clip(log_rho - peer, -50, 50))
    scales = local_scales(X, gamma)
    scales = np.maximum(
        scales, max(np.finfo(float).tiny, np.median(scales[scales > 0]) * 1e-9)
    )
    short = [
        {
            j
            for j in row
            if np.linalg.norm(X[i] - X[j]) / np.sqrt(scales[i] * scales[j]) <= 1.5
        }
        for i, row in enumerate(mutual)
    ]
    low, boundary = low_indegree(nb)
    mask = group_filter(X, low_density(density) | low, short, relative, r)
    if (~mask).sum() < 2:
        for value in np.unique(density)[::-1]:
            mask[mask & (density == value)] = False
            if (~mask).sum() >= 2:
                break
    _, groups = components(short)
    dimensions, fit = dimensions_and_fit(X, r, nb, mask)
    restored = continuity(X, tree, r, nn, density, groups, dimensions, mask, fit)
    mask &= ~restored
    if mask.sum() >= 3:
        mask &= ~protected_regions(X, nn, mask)
    active = np.flatnonzero(~mask)
    allow = bool(restored.any()) or stable_anchors(groups, dimensions, ~mask, max(3, r + 1))
    return active, r, nn, allow, bool(boundary[active].any())
