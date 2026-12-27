# NG-OPP

**Natural neighbor graph clustering with region protection and overlap-guided pointwise prefix selection**

NG-OPP takes a feature matrix and returns one cluster label per sample. It infers the number of clusters from the data. Three graph decisions determine the partition. Region protection lets small, cohesive groups participate in graph construction. Shared-neighbor overlap determines how far each sample extends its neighbor list. Affinity ranks at both endpoints determine how much each edge contributes to community detection.

## Setup

Run Python from the repository root, which contains the `ngopp` directory. The reference environment uses CPython 3.10.19. Install the numerical and graph libraries in a virtual environment.

```sh
python -m pip install numpy==2.2.5 scipy==1.15.3 scikit-learn==1.7.2 networkx==3.3 threadpoolctl==3.5.0
```

## Quick start

```python
import numpy as np
from ngopp import fit_predict

rng = np.random.default_rng(0)
X = np.vstack((
    rng.normal(loc=0.0, scale=0.15, size=(12, 2)),
    rng.normal(loc=4.0, scale=0.15, size=(12, 2)),
))
labels = fit_predict(X)
print(labels)
print(np.bincount(labels))
```

The example produces two groups of 12 in the reference environment. For your own data, pass your feature matrix directly to `fit_predict(X)`.

## Input and output

- **Input** — A dense, finite, real-valued matrix with at least two rows and one column. Rows represent samples and columns represent features. Keep identifiers and reference labels separate.
- **Preprocessing** — The implementation converts features to double precision and uses Euclidean distance on the supplied coordinates. Apply any needed imputation, encoding, scaling or projection before calling the function. To reproduce a reported partition, use the same feature representation and row order as the corresponding dataset.
- **Output** — A one-dimensional NumPy `int64` array in input row order. Labels start at zero. Use `np.unique(labels).size` for the inferred cluster count.

The [implementation notes](docs/implementation.md) describe the six steps, tie handling and fixed numerical settings.

## Experiment details

- [Benchmark scores and counts](docs/benchmarks.md)
- [Graph construction ablations](docs/ablation-scores.md)
- [Ablation counts and reassignments](docs/ablation-details.md)
- [Equal-budget runs](docs/budget-runs.md)
- [Speaker partitions](docs/speaker-partitions.md)
