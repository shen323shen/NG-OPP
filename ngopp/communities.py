import math

import networkx as nx
import numpy as np

from .neighbors import EPS

SEED = 187006


def canonical(labels):
    mapping = {}
    values = []
    for label in labels:
        label = int(label)
        if label not in mapping:
            mapping[label] = len(mapping)
        values.append(mapping[label])
    return np.asarray(values, np.int64)


def partition(active, ids, pairs, weights):
    labels = np.full(len(active), -1, np.int64)
    positions = {int(p): i for i, p in enumerate(active)}
    edge_ids = ids[pairs[:, 0]]
    masses = [math.fsum(map(float, weights[edge_ids == cid])) for cid in np.unique(ids)]
    total = math.fsum(masses)
    gammas = [mass / total if mass else 1.0 for mass in masses]
    offset = 0
    for cid, gamma in enumerate(gammas):
        nodes = active[ids == cid]
        graph = nx.Graph()
        graph.add_nodes_from(map(int, nodes))
        graph.add_weighted_edges_from(
            (int(active[i]), int(active[j]), float(w))
            for (i, j), w in zip(pairs[edge_ids == cid], weights[edge_ids == cid])
        )
        if graph.number_of_edges():
            groups = nx.community.louvain_communities(
                graph,
                weight="weight",
                resolution=gamma,
                threshold=1e-7,
                max_level=None,
                seed=SEED,
                backend=None,
            )
        else:
            groups = [{int(p)} for p in nodes]
        for group in sorted(groups, key=min):
            labels[[positions[p] for p in group]] = offset
            offset += 1
    return refine(active, ids, pairs, weights, canonical(labels), gammas)


def refine(active, ids, pairs, weights, labels, gammas):
    adj = [[] for _ in active]
    for (i, j), w in zip(pairs, weights):
        adj[i].append((int(j), float(w)))
        adj[j].append((int(i), float(w)))
    degree = np.asarray([math.fsum(w for j, w in row) for row in adj], np.float64)
    next_label = int(labels.max()) + 1
    for cid, gamma in enumerate(gammas):
        nodes = np.flatnonzero(ids == cid)
        mass = math.fsum(map(float, weights[ids[pairs[:, 0]] == cid]))
        if not mass:
            continue
        members = {}
        for i in nodes:
            members.setdefault(int(labels[i]), set()).add(int(i))
        volume = {
            key: math.fsum(float(degree[i]) for i in sorted(group))
            for key, group in members.items()
        }
        for _ in range(10):
            moved = False
            for point in nodes:
                i = int(point)
                old = int(labels[i])
                ki = float(degree[i])
                if not ki:
                    continue
                by_label = {}
                for j, w in adj[i]:
                    by_label.setdefault(int(labels[j]), []).append(w)
                scores = {key: math.fsum(values) for key, values in by_label.items()}
                candidates = sorted(set(scores) - {old})
                if len(members[old]) > 1:
                    candidates.append(next_label)
                gains = []
                for target in candidates:
                    difference = scores.get(target, 0.0) - scores.get(old, 0.0)
                    change = volume.get(target, 0.0) - volume[old] + ki
                    gain = difference / mass - gamma * ki * change / (2 * mass * mass)
                    if gain > EPS:
                        first = min(members[target]) if target in members else i
                        gains.append((gain, int(active[first]), target))
                if not gains:
                    continue
                best = max(row[0] for row in gains)
                _, target = min(
                    (first, label) for gain, first, label in gains if best - gain <= EPS
                )
                moved = True
                members[old].remove(i)
                if members[old]:
                    volume[old] = math.fsum(float(degree[j]) for j in sorted(members[old]))
                else:
                    del members[old], volume[old]
                if target == next_label:
                    members[target] = set()
                    next_label += 1
                members[target].add(i)
                volume[target] = math.fsum(float(degree[j]) for j in sorted(members[target]))
                labels[i] = target
            if not moved:
                break
    return canonical(labels)
