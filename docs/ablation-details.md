# Cluster counts and sample reassignments

These tables cover all 43 dataset versions. The first view below compares six clustering settings. The second reports input sizes and the number of samples whose assignments changed. Both views use the same dataset IDs.

[Ablation scores, graph sizes and interactions](ablation-scores.md) · [Cluster counts](#cluster-counts) · [Reassignments](#reassignments) · [Equal-budget runs](budget-runs.md)

## Cluster counts

Each prediction is the number of clusters in the final partition. **K ref** gives the number of reference classes, used only for evaluation. The six settings share the retained samples, base graph and ordered candidates.

| Stopping rule | How each sample extends its neighbor list |
| :--- | :--- |
| Base | Keep the original list. |
| First loss | Accept nonnegative scores. Stop before the first negative or undefined score. |
| Selected | Choose the shortest prefix maximizing cumulative shared-neighbor overlap above chance. The empty prefix has score zero. |
| Full | Take every eligible candidate. |

The first four predictions use affinity ranks at both endpoints. **NG-OPP** uses Selected with these endpoint weights. The last two columns use direct affinity, scaled by the maximum affinity in each component. Switching the weights on a given graph keeps its vertices, edges and resolution fixed.

### Bioinformatics

| ID | Dataset | K ref | Base | First loss | **NG-OPP** | Full | Direct, first loss | Direct, selected |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | GSE63632 | 9 | 9 | 8 | 8 | 8 | 8 | 7 |
| 2 | GSE234465 | 4 | 3 | 2 | 3 | 2 | 2 | 2 |
| 3 | MILE-60 | 5 | 5 | 5 | 5 | 5 | 4 | 4 |
| 4 | BRCA-mRNA-Train | 3 | 5 | 5 | 4 | 4 | 4 | 3 |
| 5 | Golub-Train | 2 | 4 | 4 | 3 | 3 | 3 | 3 |
| 6 | Ecoli | 8 | 11 | 9 | 9 | 9 | 8 | 8 |
| 7 | Darmanis | 9 | 6 | 6 | 6 | 5 | 5 | 4 |
| 8 | Segerstolpe | 15 | 18 | 13 | 13 | 13 | 14 | 13 |
| 9 | Biase | 5 | 4 | 4 | 4 | 2 | 3 | 3 |
| 10 | Pollen | 11 | 7 | 6 | 5 | 5 | 5 | 5 |
| 11 | RNA-Seq-801 | 5 | 6 | 6 | 6 | 6 | 6 | 6 |

### Biological measurements

| ID | Dataset | K ref | Base | First loss | **NG-OPP** | Full | Direct, first loss | Direct, selected |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | Dermatology-T004 | 6 | 7 | 7 | 7 | 7 | 7 | 7 |
| 13 | Cardiotocography-Legacy | 10 | 17 | 14 | 14 | 14 | 14 | 13 |

### Other real data

| ID | Dataset | K ref | Base | First loss | **NG-OPP** | Full | Direct, first loss | Direct, selected |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | Optdigits-Full | 10 | 13 | 13 | 13 | 13 | 13 | 13 |
| 15 | ISOLET-Train | 26 | 17 | 16 | 16 | 16 | 14 | 13 |
| 16 | USPS-Full-Z | 10 | 12 | 12 | 12 | 12 | 12 | 12 |
| 17 | Pendigits-Train | 10 | 29 | 22 | 22 | 20 | 21 | 19 |
| 18 | Soybean-CSV | 19 | 27 | 22 | 21 | 19 | 19 | 17 |
| 19 | Wolves | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| 20 | Semeion-CSV | 10 | 12 | 11 | 10 | 9 | 10 | 10 |
| 21 | Robot-LP1 | 4 | 5 | 4 | 4 | 4 | 3 | 3 |
| 22 | DBWorld-Stem | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 23 | Authorship-Paper | 4 | 7 | 5 | 5 | 5 | 5 | 5 |
| 24 | Hyptis | 4 | 5 | 4 | 4 | 4 | 3 | 3 |
| 25 | Texture-FZ | 11 | 17 | 16 | 15 | 15 | 16 | 16 |
| 26 | Satimage-CSV | 6 | 19 | 13 | 13 | 12 | 10 | 11 |
| 27 | Forest-UCI333 | 4 | 10 | 8 | 7 | 8 | 7 | 6 |
| 28 | Oils | 7 | 8 | 7 | 7 | 5 | 7 | 7 |
| 29 | MSLT-UMAP2 | 20 | 20 | 20 | 19 | 19 | 19 | 20 |

### Synthetic data

| ID | Dataset | K ref | Base | First loss | **NG-OPP** | Full | Direct, first loss | Direct, selected |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30 | CR-DensDiff-5 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 31 | CR-LowNoise-3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| 32 | CR-Cplx-18 | 8 | 10 | 9 | 9 | 9 | 9 | 9 |
| 33 | CR-HighNoise-8 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 34 | Zenodo-5K-8C-4 | 8 | 8 | 8 | 8 | 8 | 6 | 6 |
| 35 | CB120-g2mg-16-20 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 36 | CB120-h2mg-16-20 | 2 | 2 | 3 | 3 | 3 | 3 | 2 |
| 37 | UWB-D25 | 12 | 12 | 10 | 10 | 10 | 10 | 10 |
| 38 | UWB-D75 | 13 | 11 | 10 | 10 | 10 | 7 | 7 |
| 39 | UWB-N50 | 13 | 12 | 12 | 12 | 12 | 10 | 10 |
| 40 | Clus-Twonorm-2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 41 | SmoothSub-Train | 3 | 8 | 5 | 5 | 6 | 5 | 5 |
| 42 | DELTA-50-10-3 | 10 | 15 | 11 | 12 | 10 | 10 | 9 |
| 43 | OSF-3C | 3 | 5 | 6 | 3 | 3 | 4 | 3 |

## Reassignments

**n** and **d** count samples and features. **R** counts samples retained for graph construction. The three rightmost columns count samples assigned differently from NG-OPP across all **n** samples, after one-to-one label matching by maximum overlap.

Base and First loss use endpoint ranks. Direct uses the Selected graph with direct affinity. A count of zero means that the two partitions coincide up to label permutation. Equal cluster counts alone do not imply the same assignments. For example, on MILE-60, Base and NG-OPP both infer five clusters, yet their assignments differ on two samples.

### Bioinformatics assignments

| ID | Dataset | n | d | R | Base | First loss | Direct |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | GSE63632 | 189 | 192 | 154 | 13 | 1 | 20 |
| 2 | GSE234465 | 12 | 60504 | 9 | 0 | 2 | 2 |
| 3 | MILE-60 | 60 | 20172 | 50 | 2 | 0 | 8 |
| 4 | BRCA-mRNA-Train | 150 | 200 | 106 | 42 | 30 | 43 |
| 5 | Golub-Train | 38 | 7129 | 31 | 10 | 9 | 2 |
| 6 | Ecoli | 336 | 7 | 274 | 52 | 61 | 46 |
| 7 | Darmanis | 466 | 22085 | 355 | 55 | 70 | 86 |
| 8 | Segerstolpe | 3514 | 26271 | 3074 | 696 | 69 | 49 |
| 9 | Biase | 56 | 25737 | 43 | 0 | 0 | 3 |
| 10 | Pollen | 301 | 23730 | 242 | 65 | 43 | 42 |
| 11 | RNA-Seq-801 | 801 | 20531 | 648 | 0 | 0 | 0 |

### Biological measurements assignments

| ID | Dataset | n | d | R | Base | First loss | Direct |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | Dermatology-T004 | 366 | 34 | 289 | 7 | 9 | 9 |
| 13 | Cardiotocography-Legacy | 2126 | 35 | 1860 | 196 | 15 | 153 |

### Other real data assignments

| ID | Dataset | n | d | R | Base | First loss | Direct |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | Optdigits-Full | 5620 | 64 | 4759 | 73 | 20 | 58 |
| 15 | ISOLET-Train | 6238 | 617 | 5412 | 284 | 579 | 731 |
| 16 | USPS-Full-Z | 9298 | 256 | 7922 | 604 | 503 | 473 |
| 17 | Pendigits-Train | 7494 | 16 | 6405 | 1188 | 570 | 1108 |
| 18 | Soybean-CSV | 683 | 133 | 627 | 153 | 51 | 143 |
| 19 | Wolves | 25 | 9 | 19 | 0 | 0 | 0 |
| 20 | Semeion-CSV | 1593 | 256 | 1327 | 256 | 302 | 184 |
| 21 | Robot-LP1 | 88 | 90 | 74 | 17 | 1 | 11 |
| 22 | DBWorld-Stem | 64 | 3721 | 58 | 0 | 0 | 7 |
| 23 | Authorship-Paper | 841 | 70 | 691 | 181 | 1 | 3 |
| 24 | Hyptis | 30 | 7 | 25 | 11 | 0 | 7 |
| 25 | Texture-FZ | 5500 | 40 | 4713 | 886 | 279 | 347 |
| 26 | Satimage-CSV | 6435 | 36 | 5257 | 1190 | 196 | 701 |
| 27 | Forest-UCI333 | 523 | 9 | 453 | 135 | 88 | 91 |
| 28 | Oils | 96 | 7 | 82 | 10 | 1 | 0 |
| 29 | MSLT-UMAP2 | 200 | 2 | 160 | 10 | 9 | 9 |

### Synthetic data assignments

| ID | Dataset | n | d | R | Base | First loss | Direct |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 30 | CR-DensDiff-5 | 5000 | 11 | 4321 | 0 | 0 | 0 |
| 31 | CR-LowNoise-3 | 5623 | 9 | 4783 | 2 | 2 | 1 |
| 32 | CR-Cplx-18 | 5688 | 22 | 4805 | 293 | 7 | 17 |
| 33 | CR-HighNoise-8 | 6911 | 23 | 6050 | 6 | 6 | 6 |
| 34 | Zenodo-5K-8C-4 | 5000 | 20 | 4188 | 60 | 24 | 892 |
| 35 | CB120-g2mg-16-20 | 2048 | 16 | 1711 | 1 | 0 | 0 |
| 36 | CB120-h2mg-16-20 | 2048 | 16 | 1649 | 4 | 3 | 4 |
| 37 | UWB-D25 | 1595 | 25 | 1368 | 144 | 126 | 138 |
| 38 | UWB-D75 | 1596 | 75 | 1406 | 107 | 3 | 389 |
| 39 | UWB-N50 | 2900 | 20 | 1898 | 35 | 37 | 319 |
| 40 | Clus-Twonorm-2 | 5000 | 20 | 4175 | 20 | 13 | 18 |
| 41 | SmoothSub-Train | 150 | 15 | 116 | 46 | 32 | 57 |
| 42 | DELTA-50-10-3 | 3088 | 50 | 2544 | 564 | 96 | 447 |
| 43 | OSF-3C | 143 | 8 | 113 | 24 | 30 | 0 |
