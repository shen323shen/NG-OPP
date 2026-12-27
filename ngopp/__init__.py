import numpy as np
from threadpoolctl import threadpool_limits

from .communities import partition
from .graph import weighted_graph
from .restore import restore
from .screening import screen

__all__ = ["fit_predict"]


def fit_predict(X):
    if np.iscomplexobj(X):
        raise ValueError("Expected real-valued features.")
    X = np.asarray(X, dtype=np.float64, order="C")
    if X.ndim != 2 or len(X) < 2 or X.shape[1] < 1 or not np.isfinite(X).all():
        raise ValueError("Expected a finite matrix with at least two rows and one feature.")
    keys = [(tuple(map(float, row)), row.tobytes(order="C")) for row in X]
    order = np.asarray(sorted(range(len(X)), key=keys.__getitem__), np.int64)
    del keys
    X = X[order]
    with threadpool_limits(limits=1):
        active, rank, neighbors, allow, wide = screen(X)
        ids, pairs, weights = weighted_graph(X[active], rank, allow, wide)
        fixed = partition(active, ids, pairs, weights)
        labels = restore(X, active, fixed, neighbors)
    result = np.empty_like(labels)
    result[order] = labels
    return result
