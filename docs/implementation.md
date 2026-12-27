# How NG-OPP builds a partition

The public entry point is [`fit_predict(X)`](../ngopp/__init__.py). Each call sorts rows lexicographically by feature values, breaks numerical ties by row bytes, and preserves the input order of byte-identical rows. The algorithm works in this canonical order and maps the final labels back to the original row positions. All neighbor distances are Euclidean.

## 1. Find natural neighbors

[`neighbors.py`](../ngopp/neighbors.py) queries a scikit-learn KDTree. Each sample adds one outgoing choice per rank, excluding itself. Let $r$ be the first rank at which every sample receives a choice, the number receiving none stays constant for three successive ranks, or all other samples have been considered.

The initial query covers up to $\min(n-1,\max(8,\lfloor4\sqrt n\rfloor))$ other samples. The query limit doubles as needed. Choices at equal distances follow the order returned by the tree. The original lists remain available for the last step.

## 2. Decide which samples enter the graph

[`screening.py`](../ngopp/screening.py) combines two flags. One uses changes in the variance of consecutive gaps in sorted density. The other uses low incoming counts, subject to a 30% quota that keeps tied counts together. Local support in short reciprocal links can clear a flag. [`geometry.py`](../ngopp/geometry.py) checks continuity along narrow structures using opposite directions, local density, and the effective dimension of distance neighborhoods that include ties at the outer radius.

[`regions.py`](../ngopp/regions.py) then tests groups among the remaining deferred samples. With distance $d_{ij}$ and local mean positive distances $\mu_i$ and $\mu_j$, the affinity is

$$
h_{ij}=\left[1+\left(\frac{d_{ij}}{\sqrt{\mu_i\mu_j}+10^{-12}}\right)^2\right]^{-1}.
$$

Reciprocal links join samples in descending affinity order. The algorithm processes equal affinities together. For a connected group of at least three samples, $I$ is the last joining affinity, $J$ is the weaker of the previous internal bottlenecks, and $E$ is the strongest link to an outside sample. Take $E=0$ for a group with no outside link. The group enters the graph when $I>E$ and $I^2>JE$. This grants participation while leaving community membership open.

## 3. Select a prefix for each sample

[`graph.py`](../ngopp/graph.py) repeats natural-neighbor search on the retained rows. The starting rank can increase when the continuity or stable-anchor check permits expansion, or when a large tied block straddles the incoming-count quota.

Within each base component, a source with $s$ outgoing choices considers up to $\min(2s,|V|-1)-s$ additions in distance order. Every candidate uses the same base graph. Excluding both endpoints leaves $N=|V|-2$ possible shared neighbors. If the two neighbor sets have sizes $a$ and $b$ and intersection size $C$, the increment is $C-ab/N$.

The code accumulates the integer numerator $NC-ab$ because $N$ is constant within each list. Starting with the empty prefix, it updates the length only at a strict increase in the best cumulative sum. All selected prefixes enter the graph together.

## 4. Rank each edge at both endpoints

The undirected graph contains every pair selected by either endpoint. The algorithm recomputes local scales and affinities on this graph. At each endpoint, divide the number of weaker incident affinities plus half the number of equal affinities by the degree. The geometric mean of the two resulting ranks gives the edge weight. Each component scales its largest weight to one.

## 5. Find and refine communities

[`communities.py`](../ngopp/communities.py) assigns component $R$ resolution $m_R/\sum_T m_T$, where $m_R$ counts each undirected edge weight once. NetworkX 3.3 runs Louvain on each positive-mass component with seed `187006`, threshold `1e-7` and no level limit. Isolated vertices form singletons.

Refinement uses the same weights and resolution. In canonical order, each vertex considers neighboring communities and, when it belongs to a larger group, a new singleton. A move must improve modularity by more than $10^{-12}$. Among gains within $10^{-12}$ of the best, the smallest member index breaks ties, followed by the community label. Memberships update immediately. Refinement stops after a sweep with no moves or ten sweeps.

## 6. Assign deferred samples

[`restore.py`](../ngopp/restore.py) holds retained labels fixed. For each unresolved sample, a community with $c$ labeled neighbors on its original list of length $r$ receives score $(c/r)\exp(-\bar d)$, where $\bar d$ averages the locally scaled distances to those neighbors. A positive winner must be unique under relative tolerance $10^{-12}$ and absolute tolerance $10^{-15}$.

The highest-confidence assignment enters first, with canonical row index breaking ties. Each assignment updates all unresolved samples that chose that neighbor. When no unique positive winner remains, the nearest retained sample supplies each remaining label. These fallback labels do not propagate.

## Reproduction

Use the [reference software versions](../README.md#setup) to preserve nearest-neighbor tie order and Louvain behavior. During a call, `threadpoolctl` temporarily limits supported numerical thread pools to one thread. The routine reads only the input matrix and returns labels in memory.
