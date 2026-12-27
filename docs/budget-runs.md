# Equal-budget neighborhood extension

Each method gets the same number of extra directed neighbor choices on a given dataset. The 129 random allocations below cover 43 dataset versions and three seeds per version. The budget measures choices, so the number of distinct edges can vary.

[Random runs](#random-runs) · [Allocation rules](#allocation-rules) · [Paired differences](#paired-differences) · [Full precision](#full-precision) · [Ablation counts](ablation-details.md)

## Random runs

The three random allocations in Fig. 4 use the following seeds.

| Run | Allocation seed |
| :--- | ---: |
| Random 1 | 1987 |
| Random 2 | 1999 |
| Random 3 | 2027 |

**B** counts extra directed choices. **m** counts distinct undirected edges on retained samples before deferred samples join the communities. **K** is the inferred cluster count. **NMI** (normalized mutual information) and **ARI** (adjusted Rand index) are unitless scores on all samples, shown to four decimal places. The [full-precision tables](#full-precision) give the inputs for recomputing the means.

The rows use the names in [the ablation tables](ablation-details.md). In the printed budget tables, BRCA-Train, Dermatology and CTG-Legacy refer to BRCA-mRNA-Train, Dermatology-T004 and Cardiotocography-Legacy, respectively.

### Biological datasets

| Dataset | Run | B | m | K | NMI | ARI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| GSE63632 | Random 1 | 1218 | 1568 | 8 | 0.8600 | 0.7347 |
| GSE63632 | Random 2 | 1218 | 1559 | 8 | 0.8600 | 0.7347 |
| GSE63632 | Random 3 | 1218 | 1562 | 8 | 0.8600 | 0.7347 |
| GSE234465 | Random 1 | 0 | 11 | 3 | 0.7109 | 0.4615 |
| GSE234465 | Random 2 | 0 | 11 | 3 | 0.7109 | 0.4615 |
| GSE234465 | Random 3 | 0 | 11 | 3 | 0.7109 | 0.4615 |
| Biase | Random 1 | 137 | 359 | 3 | 0.7938 | 0.7387 |
| Biase | Random 2 | 137 | 355 | 4 | 0.8737 | 0.8355 |
| Biase | Random 3 | 137 | 364 | 3 | 0.7938 | 0.7387 |
| Pollen | Random 1 | 3738 | 6759 | 6 | 0.8188 | 0.7163 |
| Pollen | Random 2 | 3738 | 6775 | 6 | 0.8206 | 0.7181 |
| Pollen | Random 3 | 3738 | 6771 | 6 | 0.8188 | 0.7163 |
| Darmanis | Random 1 | 8547 | 12192 | 5 | 0.6200 | 0.4635 |
| Darmanis | Random 2 | 8547 | 12193 | 5 | 0.6200 | 0.4635 |
| Darmanis | Random 3 | 8547 | 12203 | 5 | 0.6200 | 0.4635 |
| Segerstolpe | Random 1 | 70183 | 103534 | 13 | 0.6195 | 0.3574 |
| Segerstolpe | Random 2 | 70183 | 103557 | 13 | 0.6208 | 0.3580 |
| Segerstolpe | Random 3 | 70183 | 103533 | 13 | 0.6192 | 0.3570 |
| Golub-Train | Random 1 | 138 | 245 | 3 | 0.6228 | 0.5319 |
| Golub-Train | Random 2 | 138 | 242 | 3 | 0.6228 | 0.5319 |
| Golub-Train | Random 3 | 138 | 246 | 3 | 0.6228 | 0.5319 |
| MILE-60 | Random 1 | 234 | 296 | 5 | 0.8004 | 0.7628 |
| MILE-60 | Random 2 | 234 | 294 | 5 | 0.8004 | 0.7628 |
| MILE-60 | Random 3 | 234 | 298 | 5 | 0.8004 | 0.7628 |
| RNA-Seq-801 | Random 1 | 12075 | 17407 | 6 | 0.9402 | 0.8898 |
| RNA-Seq-801 | Random 2 | 12075 | 17408 | 6 | 0.9402 | 0.8898 |
| RNA-Seq-801 | Random 3 | 12075 | 17399 | 6 | 0.9402 | 0.8898 |
| BRCA-mRNA-Train | Random 1 | 829 | 1198 | 4 | 0.7150 | 0.6072 |
| BRCA-mRNA-Train | Random 2 | 829 | 1198 | 4 | 0.7150 | 0.6072 |
| BRCA-mRNA-Train | Random 3 | 829 | 1194 | 4 | 0.6210 | 0.5334 |
| Ecoli | Random 1 | 1295 | 1739 | 9 | 0.5764 | 0.3420 |
| Ecoli | Random 2 | 1295 | 1732 | 9 | 0.5702 | 0.3314 |
| Ecoli | Random 3 | 1295 | 1734 | 9 | 0.5745 | 0.3559 |
| Dermatology-T004 | Random 1 | 2459 | 3402 | 7 | 0.8811 | 0.7800 |
| Dermatology-T004 | Random 2 | 2459 | 3395 | 7 | 0.8971 | 0.8108 |
| Dermatology-T004 | Random 3 | 2459 | 3393 | 7 | 0.8971 | 0.8108 |
| Cardiotocography-Legacy | Random 1 | 22893 | 31425 | 14 | 0.8814 | 0.6922 |
| Cardiotocography-Legacy | Random 2 | 22893 | 31417 | 14 | 0.8819 | 0.6951 |
| Cardiotocography-Legacy | Random 3 | 22893 | 31467 | 14 | 0.8815 | 0.6929 |

### Other real datasets

| Dataset | Run | B | m | K | NMI | ARI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Optdigits-Full | Random 1 | 75953 | 101165 | 13 | 0.9185 | 0.9030 |
| Optdigits-Full | Random 2 | 75953 | 101152 | 13 | 0.9182 | 0.9027 |
| Optdigits-Full | Random 3 | 75953 | 101166 | 13 | 0.9185 | 0.9031 |
| Pendigits-Train | Random 1 | 82667 | 106821 | 20 | 0.8408 | 0.7459 |
| Pendigits-Train | Random 2 | 82667 | 106808 | 21 | 0.8169 | 0.6812 |
| Pendigits-Train | Random 3 | 82667 | 106821 | 21 | 0.8358 | 0.7288 |
| USPS-Full-Z | Random 1 | 158164 | 224206 | 12 | 0.8343 | 0.7824 |
| USPS-Full-Z | Random 2 | 158164 | 224204 | 12 | 0.8342 | 0.7824 |
| USPS-Full-Z | Random 3 | 158164 | 224215 | 12 | 0.8344 | 0.7824 |
| Semeion-CSV | Random 1 | 17053 | 22176 | 10 | 0.7183 | 0.6334 |
| Semeion-CSV | Random 2 | 17053 | 22173 | 10 | 0.7356 | 0.6557 |
| Semeion-CSV | Random 3 | 17053 | 22170 | 10 | 0.7132 | 0.6208 |
| Texture-FZ | Random 1 | 70489 | 90235 | 15 | 0.8587 | 0.7874 |
| Texture-FZ | Random 2 | 70489 | 90245 | 15 | 0.8573 | 0.7852 |
| Texture-FZ | Random 3 | 70489 | 90244 | 15 | 0.8565 | 0.7878 |
| Satimage-CSV | Random 1 | 94449 | 135059 | 13 | 0.5850 | 0.4075 |
| Satimage-CSV | Random 2 | 94449 | 135067 | 12 | 0.5890 | 0.4011 |
| Satimage-CSV | Random 3 | 94449 | 135063 | 12 | 0.5894 | 0.4078 |
| Forest-UCI333 | Random 1 | 4057 | 5327 | 8 | 0.5516 | 0.3952 |
| Forest-UCI333 | Random 2 | 4057 | 5326 | 8 | 0.5557 | 0.4078 |
| Forest-UCI333 | Random 3 | 4057 | 5327 | 8 | 0.5554 | 0.4070 |
| MSLT-UMAP2 | Random 1 | 50 | 551 | 19 | 0.9690 | 0.9092 |
| MSLT-UMAP2 | Random 2 | 50 | 551 | 19 | 0.9690 | 0.9092 |
| MSLT-UMAP2 | Random 3 | 50 | 550 | 19 | 0.9690 | 0.9092 |
| ISOLET-Train | Random 1 | 113431 | 156799 | 16 | 0.7732 | 0.5143 |
| ISOLET-Train | Random 2 | 113431 | 156802 | 16 | 0.7862 | 0.5201 |
| ISOLET-Train | Random 3 | 113431 | 156793 | 16 | 0.7732 | 0.5143 |
| Authorship-Paper | Random 1 | 13719 | 19004 | 5 | 0.8907 | 0.8462 |
| Authorship-Paper | Random 2 | 13719 | 19007 | 5 | 0.8907 | 0.8462 |
| Authorship-Paper | Random 3 | 13719 | 18998 | 5 | 0.8907 | 0.8462 |
| DBWorld-Stem | Random 1 | 13 | 1648 | 2 | 0.5539 | 0.6548 |
| DBWorld-Stem | Random 2 | 13 | 1648 | 2 | 0.5539 | 0.6548 |
| DBWorld-Stem | Random 3 | 13 | 1648 | 2 | 0.5539 | 0.6548 |
| Soybean-CSV | Random 1 | 3616 | 5107 | 18 | 0.8116 | 0.5729 |
| Soybean-CSV | Random 2 | 3616 | 5134 | 19 | 0.8153 | 0.5782 |
| Soybean-CSV | Random 3 | 3616 | 5107 | 18 | 0.8093 | 0.5698 |
| Hyptis | Random 1 | 57 | 93 | 4 | 0.6153 | 0.5786 |
| Hyptis | Random 2 | 57 | 92 | 5 | 0.6472 | 0.5399 |
| Hyptis | Random 3 | 57 | 92 | 4 | 0.6153 | 0.5786 |
| Wolves | Random 1 | 49 | 76 | 3 | 0.6451 | 0.5164 |
| Wolves | Random 2 | 49 | 78 | 3 | 0.6451 | 0.5164 |
| Wolves | Random 3 | 49 | 78 | 3 | 0.6451 | 0.5164 |
| Oils | Random 1 | 298 | 435 | 6 | 0.7512 | 0.5366 |
| Oils | Random 2 | 298 | 427 | 6 | 0.7512 | 0.5366 |
| Oils | Random 3 | 298 | 437 | 5 | 0.7956 | 0.6674 |
| Robot-LP1 | Random 1 | 524 | 930 | 4 | 0.6448 | 0.4638 |
| Robot-LP1 | Random 2 | 524 | 925 | 4 | 0.6283 | 0.4344 |
| Robot-LP1 | Random 3 | 524 | 926 | 4 | 0.6448 | 0.4638 |

### Synthetic datasets

| Dataset | Run | B | m | K | NMI | ARI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| CR-LowNoise-3 | Random 1 | 76156 | 108403 | 5 | 0.9916 | 0.9966 |
| CR-LowNoise-3 | Random 2 | 76156 | 108432 | 5 | 0.9916 | 0.9966 |
| CR-LowNoise-3 | Random 3 | 76156 | 108433 | 5 | 0.9916 | 0.9966 |
| CR-HighNoise-8 | Random 1 | 168617 | 246663 | 7 | 0.9916 | 0.9940 |
| CR-HighNoise-8 | Random 2 | 168617 | 246669 | 7 | 0.9916 | 0.9940 |
| CR-HighNoise-8 | Random 3 | 168617 | 246649 | 7 | 0.9916 | 0.9940 |
| CR-DensDiff-5 | Random 1 | 138026 | 210656 | 6 | 1.0000 | 1.0000 |
| CR-DensDiff-5 | Random 2 | 138026 | 210639 | 6 | 1.0000 | 1.0000 |
| CR-DensDiff-5 | Random 3 | 138026 | 210645 | 6 | 1.0000 | 1.0000 |
| CR-Cplx-18 | Random 1 | 158326 | 257132 | 9 | 0.9458 | 0.9028 |
| CR-Cplx-18 | Random 2 | 158326 | 257144 | 9 | 0.9458 | 0.9028 |
| CR-Cplx-18 | Random 3 | 158326 | 257135 | 9 | 0.9458 | 0.9028 |
| CB120-g2mg-16-20 | Random 1 | 37622 | 54151 | 2 | 1.0000 | 1.0000 |
| CB120-g2mg-16-20 | Random 2 | 37622 | 54154 | 2 | 1.0000 | 1.0000 |
| CB120-g2mg-16-20 | Random 3 | 37622 | 54152 | 2 | 1.0000 | 1.0000 |
| CB120-h2mg-16-20 | Random 1 | 51089 | 96825 | 3 | 0.8735 | 0.9337 |
| CB120-h2mg-16-20 | Random 2 | 51089 | 96825 | 3 | 0.8735 | 0.9337 |
| CB120-h2mg-16-20 | Random 3 | 51089 | 96822 | 3 | 0.8735 | 0.9337 |
| Zenodo-5K-8C-4 | Random 1 | 100401 | 147524 | 8 | 0.8648 | 0.9247 |
| Zenodo-5K-8C-4 | Random 2 | 100401 | 147512 | 6 | 0.8165 | 0.8342 |
| Zenodo-5K-8C-4 | Random 3 | 100401 | 147521 | 8 | 0.8649 | 0.9247 |
| DELTA-50-10-3 | Random 1 | 167923 | 210189 | 11 | 0.9535 | 0.9089 |
| DELTA-50-10-3 | Random 2 | 167923 | 210171 | 11 | 0.9535 | 0.9089 |
| DELTA-50-10-3 | Random 3 | 167923 | 210176 | 11 | 0.9535 | 0.9089 |
| UWB-D25 | Random 1 | 13562 | 17984 | 10 | 0.8699 | 0.8143 |
| UWB-D25 | Random 2 | 13562 | 17988 | 10 | 0.8735 | 0.8183 |
| UWB-D25 | Random 3 | 13562 | 17987 | 10 | 0.8735 | 0.8183 |
| UWB-D75 | Random 1 | 26681 | 36118 | 10 | 0.9077 | 0.8404 |
| UWB-D75 | Random 2 | 26681 | 36126 | 10 | 0.9077 | 0.8404 |
| UWB-D75 | Random 3 | 26681 | 36123 | 10 | 0.9071 | 0.8394 |
| UWB-N50 | Random 1 | 16679 | 22918 | 11 | 0.8019 | 0.7272 |
| UWB-N50 | Random 2 | 16679 | 22929 | 12 | 0.8123 | 0.7557 |
| UWB-N50 | Random 3 | 16679 | 22935 | 12 | 0.8081 | 0.7474 |
| Clus-Twonorm-2 | Random 1 | 133557 | 203170 | 2 | 0.8304 | 0.9017 |
| Clus-Twonorm-2 | Random 2 | 133557 | 203167 | 2 | 0.8324 | 0.9032 |
| Clus-Twonorm-2 | Random 3 | 133557 | 203167 | 2 | 0.8324 | 0.9032 |
| OSF-3C | Random 1 | 467 | 661 | 3 | 1.0000 | 1.0000 |
| OSF-3C | Random 2 | 467 | 654 | 4 | 0.9208 | 0.9004 |
| OSF-3C | Random 3 | 467 | 649 | 3 | 1.0000 | 1.0000 |
| SmoothSub-Train | Random 1 | 542 | 714 | 6 | 0.5835 | 0.4900 |
| SmoothSub-Train | Random 2 | 542 | 713 | 5 | 0.6262 | 0.5475 |
| SmoothSub-Train | Random 3 | 542 | 713 | 6 | 0.5870 | 0.4958 |

## Allocation rules

For retained sample *i*, the capacity *cᵢ* is the number of extra positions in its ordered candidate list. The total capacity **C** is the sum of these capacities. Each rule uses the same retained samples, base graph and candidate order.

1. **NG-OPP** picks a prefix for each sample by cumulative excess overlap. The sum of the selected prefix lengths sets the budget **B** for both controls.
2. **Uniform** gives each eligible list one more candidate per round until the next full round would exceed **B**. For a partial round, enumerate eligible rows in canonical order and draw distinct rows uniformly without replacement using seed 187006. Each drawn row gets one more candidate.
3. **Random** arranges all **C** positions in canonical sample order and draws **B** positions uniformly without replacement. If *k* draws fall in a sample's list, that sample takes its first *k* candidates. The draws set the prefix length. The distance order determines the neighbors.

Both controls start a fresh NumPy `default_rng` for each dataset and allocation seed. All runs recompute local scales, endpoint weights and resolutions on the resulting graph. They use the same Louvain seed (187006), refinement, reassignment and scoring rules. When **B** is zero, all three rules give the same graph.

Let **m₀** denote the number of undirected edges in the base graph. Each extra choice either adds one undirected edge or makes a one-sided link reciprocal. The number of new reciprocal pairs is **B − (m − m₀)**. For Biase, **B = 137** and **m₀ = 285**. Random 1 ends with 359 edges, so 74 choices add edges and 63 complete reciprocal pairs.

## Paired differences

For each dataset, the random baseline averages the three runs equally before rounding. For each score, subtract Uniform or that random mean from NG-OPP. The summary below averages these differences within each source and then gives all sources equal weight. The four CR datasets share one source, the two CB120 datasets share one, and the three UWB datasets share one. The other 34 datasets each contribute one source.

The tables below report mean differences and wins, ties and losses (**W/T/L**) for NG-OPP by dataset version. A tie means the absolute difference is at most 10⁻¹². A signed ε denotes a nonzero difference below 0.00005 in absolute value. The biological group includes the bioinformatics and biological measurement groups.

### NG-OPP minus Uniform

| Group | Versions | Sources | ΔNMI | NMI W/T/L | ΔARI | ARI W/T/L |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Biological | 13 | 13 | +0.0052 | 3/8/2 | +0.0008 | 3/8/2 |
| Bioinformatics | 11 | 11 | +0.0061 | 2/7/2 | +0.0008 | 2/7/2 |
| Measurements | 2 | 2 | +ε | 1/1/0 | +0.0002 | 1/1/0 |
| Other real | 16 | 16 | +0.0001 | 4/7/5 | -0.0007 | 5/7/4 |
| Synthetic | 14 | 8 | +0.0209 | 5/7/2 | +0.0254 | 4/7/3 |
| All | 43 | 37 | +0.0064 | 12/22/9 | +0.0054 | 12/22/9 |

### NG-OPP minus Random

| Group | Versions | Sources | ΔNMI | NMI W/T/L | ΔARI | ARI W/T/L |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Biological | 13 | 13 | -0.0016 | 2/5/6 | -0.0065 | 3/5/5 |
| Bioinformatics | 11 | 11 | -0.0009 | 2/5/4 | -0.0058 | 3/5/3 |
| Measurements | 2 | 2 | -0.0054 | 0/0/2 | -0.0106 | 0/0/2 |
| Other real | 16 | 16 | +0.0003 | 4/4/8 | -0.0010 | 5/4/7 |
| Synthetic | 14 | 8 | +0.0185 | 7/5/2 | +0.0227 | 7/5/2 |
| All | 43 | 37 | +0.0036 | 13/14/16 | +0.0022 | 15/14/14 |

## Full precision

The following tables preserve the recorded NMI and ARI values for NG-OPP, Uniform and the three random runs. The graph counts **m₀**, **C**, **B** and **m** use the definitions above. Compute means from these scores before rounding the results for display.

<details>
<summary>Biological datasets (13 versions)</summary>

| Dataset | Rule or run | m₀ | C | B | m | K | NMI | ARI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GSE63632 | NG-OPP | 884 | 1386 | 1218 | 1526 | 8 | 0.8600239475310497 | 0.7347242467721822 |
| GSE63632 | Uniform | 884 | 1386 | 1218 | 1554 | 8 | 0.8600239475310497 | 0.7347242467721822 |
| GSE63632 | Random 1 | 884 | 1386 | 1218 | 1568 | 8 | 0.8600239475310497 | 0.7347242467721822 |
| GSE63632 | Random 2 | 884 | 1386 | 1218 | 1559 | 8 | 0.8600239475310497 | 0.7347242467721822 |
| GSE63632 | Random 3 | 884 | 1386 | 1218 | 1562 | 8 | 0.8600239475310497 | 0.7347242467721822 |
| GSE234465 | NG-OPP | 11 | 14 | 0 | 11 | 3 | 0.7109114660643395 | 0.46153846153846156 |
| GSE234465 | Uniform | 11 | 14 | 0 | 11 | 3 | 0.7109114660643395 | 0.46153846153846156 |
| GSE234465 | Random 1 | 11 | 14 | 0 | 11 | 3 | 0.7109114660643395 | 0.46153846153846156 |
| GSE234465 | Random 2 | 11 | 14 | 0 | 11 | 3 | 0.7109114660643395 | 0.46153846153846156 |
| GSE234465 | Random 3 | 11 | 14 | 0 | 11 | 3 | 0.7109114660643395 | 0.46153846153846156 |
| Biase | NG-OPP | 285 | 430 | 137 | 333 | 4 | 0.8736539626816451 | 0.8355270314369629 |
| Biase | Uniform | 285 | 430 | 137 | 352 | 3 | 0.7937926645902021 | 0.7387148768510052 |
| Biase | Random 1 | 285 | 430 | 137 | 359 | 3 | 0.7937926645902021 | 0.7387148768510052 |
| Biase | Random 2 | 285 | 430 | 137 | 355 | 4 | 0.8736539626816451 | 0.8355270314369629 |
| Biase | Random 3 | 285 | 430 | 137 | 364 | 3 | 0.7937926645902021 | 0.7387148768510052 |
| Pollen | NG-OPP | 4436 | 6776 | 3738 | 6668 | 5 | 0.7960234995484063 | 0.6136897635640233 |
| Pollen | Uniform | 4436 | 6776 | 3738 | 6753 | 6 | 0.818800484425668 | 0.7162961161834428 |
| Pollen | Random 1 | 4436 | 6776 | 3738 | 6759 | 6 | 0.818800484425668 | 0.7162961161834428 |
| Pollen | Random 2 | 4436 | 6776 | 3738 | 6775 | 6 | 0.8205910286072019 | 0.7181097724812826 |
| Pollen | Random 3 | 4436 | 6776 | 3738 | 6771 | 6 | 0.818800484425668 | 0.7162961161834428 |
| Darmanis | NG-OPP | 6786 | 8875 | 8547 | 12112 | 6 | 0.6313858094148188 | 0.4791524717112694 |
| Darmanis | Uniform | 6786 | 8875 | 8547 | 12198 | 5 | 0.6199663891340129 | 0.4635389245805973 |
| Darmanis | Random 1 | 6786 | 8875 | 8547 | 12192 | 5 | 0.6199663891340129 | 0.4635389245805973 |
| Darmanis | Random 2 | 6786 | 8875 | 8547 | 12193 | 5 | 0.6199663891340129 | 0.4635389245805973 |
| Darmanis | Random 3 | 6786 | 8875 | 8547 | 12203 | 5 | 0.6199663891340129 | 0.4635389245805973 |
| Segerstolpe | NG-OPP | 51516 | 70702 | 70183 | 103416 | 13 | 0.6197066043099915 | 0.3575437669174854 |
| Segerstolpe | Uniform | 51516 | 70702 | 70183 | 103531 | 13 | 0.6207607279452381 | 0.35803844825255854 |
| Segerstolpe | Random 1 | 51516 | 70702 | 70183 | 103534 | 13 | 0.6195040862519972 | 0.3574252409471697 |
| Segerstolpe | Random 2 | 51516 | 70702 | 70183 | 103557 | 13 | 0.6207607279452381 | 0.35803844825255854 |
| Segerstolpe | Random 3 | 51516 | 70702 | 70183 | 103533 | 13 | 0.6191546852426033 | 0.3569924021080026 |
| Golub-Train | NG-OPP | 156 | 217 | 138 | 236 | 3 | 0.6228237480505832 | 0.5319463917848778 |
| Golub-Train | Uniform | 156 | 217 | 138 | 245 | 3 | 0.6228237480505832 | 0.5319463917848778 |
| Golub-Train | Random 1 | 156 | 217 | 138 | 245 | 3 | 0.6228237480505832 | 0.5319463917848778 |
| Golub-Train | Random 2 | 156 | 217 | 138 | 242 | 3 | 0.6228237480505832 | 0.5319463917848778 |
| Golub-Train | Random 3 | 156 | 217 | 138 | 246 | 3 | 0.6228237480505832 | 0.5319463917848778 |
| MILE-60 | NG-OPP | 167 | 250 | 234 | 291 | 5 | 0.8003626455339792 | 0.762801134415807 |
| MILE-60 | Uniform | 167 | 250 | 234 | 297 | 5 | 0.8003626455339792 | 0.762801134415807 |
| MILE-60 | Random 1 | 167 | 250 | 234 | 296 | 5 | 0.8003626455339792 | 0.762801134415807 |
| MILE-60 | Random 2 | 167 | 250 | 234 | 294 | 5 | 0.8003626455339792 | 0.762801134415807 |
| MILE-60 | Random 3 | 167 | 250 | 234 | 298 | 5 | 0.8003626455339792 | 0.762801134415807 |
| RNA-Seq-801 | NG-OPP | 9324 | 12312 | 12075 | 17354 | 6 | 0.9402495160104164 | 0.8897846112419412 |
| RNA-Seq-801 | Uniform | 9324 | 12312 | 12075 | 17403 | 6 | 0.9402495160104164 | 0.8897846112419412 |
| RNA-Seq-801 | Random 1 | 9324 | 12312 | 12075 | 17407 | 6 | 0.9402495160104164 | 0.8897846112419412 |
| RNA-Seq-801 | Random 2 | 9324 | 12312 | 12075 | 17408 | 6 | 0.9402495160104164 | 0.8897846112419412 |
| RNA-Seq-801 | Random 3 | 9324 | 12312 | 12075 | 17399 | 6 | 0.9402495160104164 | 0.8897846112419412 |
| BRCA-mRNA-Train | NG-OPP | 645 | 848 | 829 | 1194 | 4 | 0.636437302709804 | 0.553587169946038 |
| BRCA-mRNA-Train | Uniform | 645 | 848 | 829 | 1201 | 4 | 0.636437302709804 | 0.553587169946038 |
| BRCA-mRNA-Train | Random 1 | 645 | 848 | 829 | 1198 | 4 | 0.7149685848435806 | 0.607189443765533 |
| BRCA-mRNA-Train | Random 2 | 645 | 848 | 829 | 1198 | 4 | 0.7149685848435806 | 0.607189443765533 |
| BRCA-mRNA-Train | Random 3 | 645 | 848 | 829 | 1194 | 4 | 0.6210055103403468 | 0.5334426526693969 |
| Ecoli | NG-OPP | 899 | 1370 | 1295 | 1707 | 9 | 0.570182872905081 | 0.3313527584716651 |
| Ecoli | Uniform | 899 | 1370 | 1295 | 1731 | 9 | 0.570182872905081 | 0.3313527584716651 |
| Ecoli | Random 1 | 899 | 1370 | 1295 | 1739 | 9 | 0.576366913999284 | 0.3420167836685507 |
| Ecoli | Random 2 | 899 | 1370 | 1295 | 1732 | 9 | 0.570182872905081 | 0.3313527584716651 |
| Ecoli | Random 3 | 899 | 1370 | 1295 | 1734 | 9 | 0.5744805147086505 | 0.3558724588306392 |
| Dermatology-T004 | NG-OPP | 1778 | 2601 | 2459 | 3376 | 7 | 0.8811448458595338 | 0.7800235254551037 |
| Dermatology-T004 | Uniform | 1778 | 2601 | 2459 | 3391 | 7 | 0.8811448458595338 | 0.7800235254551037 |
| Dermatology-T004 | Random 1 | 1778 | 2601 | 2459 | 3402 | 7 | 0.8811448458595338 | 0.7800235254551037 |
| Dermatology-T004 | Random 2 | 1778 | 2601 | 2459 | 3395 | 7 | 0.8970712901818764 | 0.8107707904553726 |
| Dermatology-T004 | Random 3 | 1778 | 2601 | 2459 | 3393 | 7 | 0.8970712901818764 | 0.8107707904553726 |
| Cardiotocography-Legacy | NG-OPP | 16199 | 24180 | 22893 | 31335 | 14 | 0.8814497474697061 | 0.6926907956727886 |
| Cardiotocography-Legacy | Uniform | 16199 | 24180 | 22893 | 31427 | 14 | 0.8813505105310669 | 0.6922044763562656 |
| Cardiotocography-Legacy | Random 1 | 16199 | 24180 | 22893 | 31425 | 14 | 0.8813505105310669 | 0.6922044763562656 |
| Cardiotocography-Legacy | Random 2 | 16199 | 24180 | 22893 | 31417 | 14 | 0.8819373326365681 | 0.6950613660039738 |
| Cardiotocography-Legacy | Random 3 | 16199 | 24180 | 22893 | 31467 | 14 | 0.8815013421615482 | 0.6929013211915273 |

</details>

<details>
<summary>Other real datasets (16 versions)</summary>

| Dataset | Rule or run | m₀ | C | B | m | K | NMI | ARI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Optdigits-Full | NG-OPP | 51567 | 76144 | 75953 | 101110 | 13 | 0.918188184087027 | 0.9028261004590656 |
| Optdigits-Full | Uniform | 51567 | 76144 | 75953 | 101150 | 13 | 0.918188184087027 | 0.9028261004590656 |
| Optdigits-Full | Random 1 | 51567 | 76144 | 75953 | 101165 | 13 | 0.9185033468119115 | 0.902980961463444 |
| Optdigits-Full | Random 2 | 51567 | 76144 | 75953 | 101152 | 13 | 0.9181532452629199 | 0.9027239465755886 |
| Optdigits-Full | Random 3 | 51567 | 76144 | 75953 | 101166 | 13 | 0.9185383037537256 | 0.9030830776396273 |
| Pendigits-Train | NG-OPP | 54335 | 83103 | 82667 | 106738 | 22 | 0.8265496821441497 | 0.6963249410629595 |
| Pendigits-Train | Uniform | 54335 | 83103 | 82667 | 106828 | 21 | 0.8356913197947823 | 0.7281057326762604 |
| Pendigits-Train | Random 1 | 54335 | 83103 | 82667 | 106821 | 20 | 0.8407894861638678 | 0.7459345541861493 |
| Pendigits-Train | Random 2 | 54335 | 83103 | 82667 | 106808 | 21 | 0.8169367834108806 | 0.6811582880168996 |
| Pendigits-Train | Random 3 | 54335 | 83103 | 82667 | 106821 | 21 | 0.8357503392044529 | 0.7287931426261944 |
| USPS-Full-Z | NG-OPP | 113304 | 158440 | 158164 | 224132 | 12 | 0.8335614673935708 | 0.7764061162760715 |
| USPS-Full-Z | Uniform | 113304 | 158440 | 158164 | 224195 | 12 | 0.8339898015761734 | 0.7767816575585583 |
| USPS-Full-Z | Random 1 | 113304 | 158440 | 158164 | 224206 | 12 | 0.8342566513143888 | 0.7824122347198841 |
| USPS-Full-Z | Random 2 | 113304 | 158440 | 158164 | 224204 | 12 | 0.8341857451200795 | 0.7823934304905815 |
| USPS-Full-Z | Random 3 | 113304 | 158440 | 158164 | 224215 | 12 | 0.8343915334512902 | 0.7823632505183641 |
| Semeion-CSV | NG-OPP | 11428 | 17251 | 17053 | 22123 | 10 | 0.7140895259690778 | 0.6249614898275323 |
| Semeion-CSV | Uniform | 11428 | 17251 | 17053 | 22165 | 10 | 0.7140895259690778 | 0.6249614898275323 |
| Semeion-CSV | Random 1 | 11428 | 17251 | 17053 | 22176 | 10 | 0.7183361464975769 | 0.6334161306284827 |
| Semeion-CSV | Random 2 | 11428 | 17251 | 17053 | 22173 | 10 | 0.7355698108719504 | 0.6557474277863984 |
| Semeion-CSV | Random 3 | 11428 | 17251 | 17053 | 22170 | 10 | 0.7132122225099291 | 0.6208133651576834 |
| Texture-FZ | NG-OPP | 45616 | 70695 | 70489 | 90188 | 15 | 0.8568556138917685 | 0.7895316378549946 |
| Texture-FZ | Uniform | 45616 | 70695 | 70489 | 90251 | 15 | 0.858668262294083 | 0.7873888899370859 |
| Texture-FZ | Random 1 | 45616 | 70695 | 70489 | 90235 | 15 | 0.858668262294083 | 0.7873888899370859 |
| Texture-FZ | Random 2 | 45616 | 70695 | 70489 | 90245 | 15 | 0.8573059754018452 | 0.785176594199281 |
| Texture-FZ | Random 3 | 45616 | 70695 | 70489 | 90244 | 15 | 0.8564733841188381 | 0.7878074762728136 |
| Satimage-CSV | NG-OPP | 67652 | 94626 | 94449 | 135019 | 13 | 0.5876593609971463 | 0.4081455030784812 |
| Satimage-CSV | Uniform | 67652 | 94626 | 94449 | 135083 | 13 | 0.5850463710238707 | 0.40750683481819455 |
| Satimage-CSV | Random 1 | 67652 | 94626 | 94449 | 135059 | 13 | 0.5850463710238707 | 0.40750683481819455 |
| Satimage-CSV | Random 2 | 67652 | 94626 | 94449 | 135067 | 12 | 0.5889954137942921 | 0.40112290295192676 |
| Satimage-CSV | Random 3 | 67652 | 94626 | 94449 | 135063 | 12 | 0.5893586983266773 | 0.4077747283366909 |
| Forest-UCI333 | NG-OPP | 2687 | 4077 | 4057 | 5321 | 7 | 0.560058507914615 | 0.4361754585035825 |
| Forest-UCI333 | Uniform | 2687 | 4077 | 4057 | 5324 | 8 | 0.555411408323599 | 0.4069526511403266 |
| Forest-UCI333 | Random 1 | 2687 | 4077 | 4057 | 5327 | 8 | 0.551617922206433 | 0.3952429567331153 |
| Forest-UCI333 | Random 2 | 2687 | 4077 | 4057 | 5326 | 8 | 0.5557418597606119 | 0.4077816601390191 |
| Forest-UCI333 | Random 3 | 2687 | 4077 | 4057 | 5327 | 8 | 0.555411408323599 | 0.4069526511403266 |
| MSLT-UMAP2 | NG-OPP | 526 | 288 | 50 | 545 | 19 | 0.9689688129112917 | 0.9091870353056409 |
| MSLT-UMAP2 | Uniform | 526 | 288 | 50 | 546 | 19 | 0.9689688129112917 | 0.9091870353056409 |
| MSLT-UMAP2 | Random 1 | 526 | 288 | 50 | 551 | 19 | 0.9689688129112917 | 0.9091870353056409 |
| MSLT-UMAP2 | Random 2 | 526 | 288 | 50 | 551 | 19 | 0.9689688129112917 | 0.9091870353056409 |
| MSLT-UMAP2 | Random 3 | 526 | 288 | 50 | 550 | 19 | 0.9689688129112917 | 0.9091870353056409 |
| ISOLET-Train | NG-OPP | 80682 | 113652 | 113431 | 156737 | 16 | 0.7862574558390988 | 0.5202088688936288 |
| ISOLET-Train | Uniform | 80682 | 113652 | 113431 | 156789 | 16 | 0.7862326135316594 | 0.5200566737090215 |
| ISOLET-Train | Random 1 | 80682 | 113652 | 113431 | 156799 | 16 | 0.7731891756822806 | 0.5143322335322321 |
| ISOLET-Train | Random 2 | 80682 | 113652 | 113431 | 156802 | 16 | 0.7862326135316594 | 0.5200566737090215 |
| ISOLET-Train | Random 3 | 80682 | 113652 | 113431 | 156793 | 16 | 0.7731891756822806 | 0.5143322335322321 |
| Authorship-Paper | NG-OPP | 9952 | 13820 | 13719 | 18964 | 5 | 0.8906959950636736 | 0.8462060848595041 |
| Authorship-Paper | Uniform | 9952 | 13820 | 13719 | 19004 | 5 | 0.8906959950636736 | 0.8462060848595041 |
| Authorship-Paper | Random 1 | 9952 | 13820 | 13719 | 19004 | 5 | 0.8906959950636736 | 0.8462060848595041 |
| Authorship-Paper | Random 2 | 9952 | 13820 | 13719 | 19007 | 5 | 0.8906959950636736 | 0.8462060848595041 |
| Authorship-Paper | Random 3 | 9952 | 13820 | 13719 | 18998 | 5 | 0.8906959950636736 | 0.8462060848595041 |
| DBWorld-Stem | NG-OPP | 1646 | 174 | 13 | 1651 | 2 | 0.5538951542138048 | 0.6547833095666191 |
| DBWorld-Stem | Uniform | 1646 | 174 | 13 | 1647 | 2 | 0.5538951542138048 | 0.6547833095666191 |
| DBWorld-Stem | Random 1 | 1646 | 174 | 13 | 1648 | 2 | 0.5538951542138048 | 0.6547833095666191 |
| DBWorld-Stem | Random 2 | 1646 | 174 | 13 | 1648 | 2 | 0.5538951542138048 | 0.6547833095666191 |
| DBWorld-Stem | Random 3 | 1646 | 174 | 13 | 1648 | 2 | 0.5538951542138048 | 0.6547833095666191 |
| Soybean-CSV | NG-OPP | 2802 | 4277 | 3616 | 5061 | 21 | 0.8168561291513332 | 0.5568972617957428 |
| Soybean-CSV | Uniform | 2802 | 4277 | 3616 | 5113 | 17 | 0.8313919167884631 | 0.5885714537173451 |
| Soybean-CSV | Random 1 | 2802 | 4277 | 3616 | 5107 | 18 | 0.8116233458306512 | 0.5728897594072918 |
| Soybean-CSV | Random 2 | 2802 | 4277 | 3616 | 5134 | 19 | 0.8153143365388629 | 0.5781673499258312 |
| Soybean-CSV | Random 3 | 2802 | 4277 | 3616 | 5107 | 18 | 0.8092844543562778 | 0.5697505850468159 |
| Hyptis | NG-OPP | 51 | 75 | 57 | 87 | 4 | 0.6153083453946305 | 0.5785964612360031 |
| Hyptis | Uniform | 51 | 75 | 57 | 93 | 4 | 0.6153083453946305 | 0.5785964612360031 |
| Hyptis | Random 1 | 51 | 75 | 57 | 93 | 4 | 0.6153083453946305 | 0.5785964612360031 |
| Hyptis | Random 2 | 51 | 75 | 57 | 92 | 5 | 0.6472457672147416 | 0.5398912058023572 |
| Hyptis | Random 3 | 51 | 75 | 57 | 92 | 4 | 0.6153083453946305 | 0.5785964612360031 |
| Wolves | NG-OPP | 48 | 76 | 49 | 71 | 3 | 0.6450635159785716 | 0.5164410058027079 |
| Wolves | Uniform | 48 | 76 | 49 | 78 | 3 | 0.6450635159785716 | 0.5164410058027079 |
| Wolves | Random 1 | 48 | 76 | 49 | 76 | 3 | 0.6450635159785716 | 0.5164410058027079 |
| Wolves | Random 2 | 48 | 76 | 49 | 78 | 3 | 0.6450635159785716 | 0.5164410058027079 |
| Wolves | Random 3 | 48 | 76 | 49 | 78 | 3 | 0.6450635159785716 | 0.5164410058027079 |
| Oils | NG-OPP | 258 | 410 | 298 | 398 | 7 | 0.7797245066265951 | 0.5723313998787983 |
| Oils | Uniform | 258 | 410 | 298 | 428 | 6 | 0.7512466949307248 | 0.5366048526134309 |
| Oils | Random 1 | 258 | 410 | 298 | 435 | 6 | 0.7512466949307248 | 0.5366048526134309 |
| Oils | Random 2 | 258 | 410 | 298 | 427 | 6 | 0.7512466949307248 | 0.5366048526134309 |
| Oils | Random 3 | 258 | 410 | 298 | 437 | 5 | 0.7955995337067875 | 0.667448983650901 |
| Robot-LP1 | NG-OPP | 495 | 666 | 524 | 905 | 4 | 0.6360522873734928 | 0.4482347617838894 |
| Robot-LP1 | Uniform | 495 | 666 | 524 | 930 | 4 | 0.6448003614784708 | 0.4637600242610716 |
| Robot-LP1 | Random 1 | 495 | 666 | 524 | 930 | 4 | 0.6448003614784708 | 0.4637600242610716 |
| Robot-LP1 | Random 2 | 495 | 666 | 524 | 925 | 4 | 0.6282991683954857 | 0.434351455520908 |
| Robot-LP1 | Random 3 | 495 | 666 | 524 | 926 | 4 | 0.6448003614784708 | 0.4637600242610716 |

</details>

<details>
<summary>Synthetic datasets (14 versions)</summary>

| Dataset | Rule or run | m₀ | C | B | m | K | NMI | ARI |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CR-LowNoise-3 | NG-OPP | 54305 | 76528 | 76156 | 108327 | 5 | 0.9915663523751936 | 0.9965868005180624 |
| CR-LowNoise-3 | Uniform | 54305 | 76528 | 76156 | 108416 | 5 | 0.9915663523751936 | 0.9965868005180624 |
| CR-LowNoise-3 | Random 1 | 54305 | 76528 | 76156 | 108403 | 5 | 0.9915663523751936 | 0.9965868005180624 |
| CR-LowNoise-3 | Random 2 | 54305 | 76528 | 76156 | 108432 | 5 | 0.9915663523751936 | 0.9965868005180624 |
| CR-LowNoise-3 | Random 3 | 54305 | 76528 | 76156 | 108433 | 5 | 0.9915663523751936 | 0.9965868005180624 |
| CR-HighNoise-8 | NG-OPP | 125648 | 169400 | 168617 | 246438 | 7 | 0.9926126103292687 | 0.9948526018846702 |
| CR-HighNoise-8 | Uniform | 125648 | 169400 | 168617 | 246651 | 7 | 0.9910992257930774 | 0.9935823962903846 |
| CR-HighNoise-8 | Random 1 | 125648 | 169400 | 168617 | 246663 | 7 | 0.9916358488180856 | 0.9939905223419656 |
| CR-HighNoise-8 | Random 2 | 125648 | 169400 | 168617 | 246669 | 7 | 0.9916358488180856 | 0.9939905223419656 |
| CR-HighNoise-8 | Random 3 | 125648 | 169400 | 168617 | 246649 | 7 | 0.9916358488180856 | 0.9939905223419656 |
| CR-DensDiff-5 | NG-OPP | 106728 | 138272 | 138026 | 210629 | 6 | 1.0 | 1.0 |
| CR-DensDiff-5 | Uniform | 106728 | 138272 | 138026 | 210648 | 6 | 1.0 | 1.0 |
| CR-DensDiff-5 | Random 1 | 106728 | 138272 | 138026 | 210656 | 6 | 1.0 | 1.0 |
| CR-DensDiff-5 | Random 2 | 106728 | 138272 | 138026 | 210639 | 6 | 1.0 | 1.0 |
| CR-DensDiff-5 | Random 3 | 106728 | 138272 | 138026 | 210645 | 6 | 1.0 | 1.0 |
| CR-Cplx-18 | NG-OPP | 130121 | 158565 | 158326 | 257085 | 9 | 0.945804245267279 | 0.9028335475593613 |
| CR-Cplx-18 | Uniform | 130121 | 158565 | 158326 | 257133 | 9 | 0.945804245267279 | 0.9028335475593613 |
| CR-Cplx-18 | Random 1 | 130121 | 158565 | 158326 | 257132 | 9 | 0.945804245267279 | 0.9028335475593613 |
| CR-Cplx-18 | Random 2 | 130121 | 158565 | 158326 | 257144 | 9 | 0.945804245267279 | 0.9028335475593613 |
| CR-Cplx-18 | Random 3 | 130121 | 158565 | 158326 | 257135 | 9 | 0.945804245267279 | 0.9028335475593613 |
| CB120-g2mg-16-20 | NG-OPP | 27550 | 37642 | 37622 | 54147 | 2 | 1.0 | 1.0 |
| CB120-g2mg-16-20 | Uniform | 27550 | 37642 | 37622 | 54153 | 2 | 1.0 | 1.0 |
| CB120-g2mg-16-20 | Random 1 | 27550 | 37642 | 37622 | 54151 | 2 | 1.0 | 1.0 |
| CB120-g2mg-16-20 | Random 2 | 27550 | 37642 | 37622 | 54154 | 2 | 1.0 | 1.0 |
| CB120-g2mg-16-20 | Random 3 | 27550 | 37642 | 37622 | 54152 | 2 | 1.0 | 1.0 |
| CB120-h2mg-16-20 | NG-OPP | 49216 | 51119 | 51089 | 96821 | 3 | 0.8734553747733083 | 0.9337205403250254 |
| CB120-h2mg-16-20 | Uniform | 49216 | 51119 | 51089 | 96824 | 3 | 0.8734553747733083 | 0.9337205403250254 |
| CB120-h2mg-16-20 | Random 1 | 49216 | 51119 | 51089 | 96825 | 3 | 0.8734553747733083 | 0.9337205403250254 |
| CB120-h2mg-16-20 | Random 2 | 49216 | 51119 | 51089 | 96825 | 3 | 0.8734553747733083 | 0.9337205403250254 |
| CB120-h2mg-16-20 | Random 3 | 49216 | 51119 | 51089 | 96822 | 3 | 0.8734553747733083 | 0.9337205403250254 |
| Zenodo-5K-8C-4 | NG-OPP | 75582 | 100512 | 100401 | 147503 | 8 | 0.8648644659955785 | 0.9247152819083814 |
| Zenodo-5K-8C-4 | Uniform | 75582 | 100512 | 100401 | 147518 | 8 | 0.8647652542430406 | 0.924724136500745 |
| Zenodo-5K-8C-4 | Random 1 | 75582 | 100512 | 100401 | 147524 | 8 | 0.8647652542430406 | 0.924724136500745 |
| Zenodo-5K-8C-4 | Random 2 | 75582 | 100512 | 100401 | 147512 | 6 | 0.8164595100146185 | 0.8342328567548078 |
| Zenodo-5K-8C-4 | Random 3 | 75582 | 100512 | 100401 | 147521 | 8 | 0.8648644659955785 | 0.9247152819083814 |
| DELTA-50-10-3 | NG-OPP | 110301 | 183168 | 167923 | 205128 | 12 | 0.9657347866403149 | 0.9230153861086291 |
| DELTA-50-10-3 | Uniform | 110301 | 183168 | 167923 | 210085 | 11 | 0.9535245676623648 | 0.9088936876623542 |
| DELTA-50-10-3 | Random 1 | 110301 | 183168 | 167923 | 210189 | 11 | 0.9535245676623648 | 0.9088936876623542 |
| DELTA-50-10-3 | Random 2 | 110301 | 183168 | 167923 | 210171 | 11 | 0.9535245676623648 | 0.9088936876623542 |
| DELTA-50-10-3 | Random 3 | 110301 | 183168 | 167923 | 210176 | 11 | 0.9535245676623648 | 0.9088936876623542 |
| UWB-D25 | NG-OPP | 9152 | 13680 | 13562 | 17948 | 10 | 0.8698597570271462 | 0.8142559143765231 |
| UWB-D25 | Uniform | 9152 | 13680 | 13562 | 17991 | 10 | 0.8735207689195579 | 0.8183056101795914 |
| UWB-D25 | Random 1 | 9152 | 13680 | 13562 | 17984 | 10 | 0.8698597570271462 | 0.8142559143765231 |
| UWB-D25 | Random 2 | 9152 | 13680 | 13562 | 17988 | 10 | 0.8735207689195579 | 0.8183056101795914 |
| UWB-D25 | Random 3 | 9152 | 13680 | 13562 | 17987 | 10 | 0.8735207689195579 | 0.8183056101795914 |
| UWB-D75 | NG-OPP | 18494 | 26714 | 26681 | 36108 | 10 | 0.9077097128715359 | 0.8403628090280234 |
| UWB-D75 | Uniform | 18494 | 26714 | 26681 | 36121 | 10 | 0.9077097128715359 | 0.8403628090280234 |
| UWB-D75 | Random 1 | 18494 | 26714 | 26681 | 36118 | 10 | 0.9077097128715359 | 0.8403628090280234 |
| UWB-D75 | Random 2 | 18494 | 26714 | 26681 | 36126 | 10 | 0.9077097128715359 | 0.8403628090280234 |
| UWB-D75 | Random 3 | 18494 | 26714 | 26681 | 36123 | 10 | 0.9071325100485685 | 0.8394283630268078 |
| UWB-N50 | NG-OPP | 11459 | 17082 | 16679 | 22844 | 12 | 0.8055702559671898 | 0.7419018624952383 |
| UWB-N50 | Uniform | 11459 | 17082 | 16679 | 22938 | 12 | 0.8082235458781816 | 0.746075808314704 |
| UWB-N50 | Random 1 | 11459 | 17082 | 16679 | 22918 | 11 | 0.8019459737611228 | 0.7271716485065406 |
| UWB-N50 | Random 2 | 11459 | 17082 | 16679 | 22929 | 12 | 0.8123017615481474 | 0.7557113340810087 |
| UWB-N50 | Random 3 | 11459 | 17082 | 16679 | 22935 | 12 | 0.8080738519997525 | 0.7473971876794892 |
| Clus-Twonorm-2 | NG-OPP | 103307 | 133600 | 133557 | 203165 | 2 | 0.8324389760815476 | 0.9032407849485631 |
| Clus-Twonorm-2 | Uniform | 103307 | 133600 | 133557 | 203175 | 2 | 0.8324389760815476 | 0.9032407849485631 |
| Clus-Twonorm-2 | Random 1 | 103307 | 133600 | 133557 | 203170 | 2 | 0.8303733211002559 | 0.9017204828130551 |
| Clus-Twonorm-2 | Random 2 | 103307 | 133600 | 133557 | 203167 | 2 | 0.8324389760815476 | 0.9032407849485631 |
| Clus-Twonorm-2 | Random 3 | 103307 | 133600 | 133557 | 203167 | 2 | 0.8324389760815476 | 0.9032407849485631 |
| OSF-3C | NG-OPP | 366 | 565 | 467 | 644 | 3 | 1.0 | 1.0 |
| OSF-3C | Uniform | 366 | 565 | 467 | 649 | 4 | 0.9208277028138361 | 0.9003927790569433 |
| OSF-3C | Random 1 | 366 | 565 | 467 | 661 | 3 | 1.0 | 1.0 |
| OSF-3C | Random 2 | 366 | 565 | 467 | 654 | 4 | 0.9208277028138361 | 0.9003927790569433 |
| OSF-3C | Random 3 | 366 | 565 | 467 | 649 | 3 | 1.0 | 1.0 |
| SmoothSub-Train | NG-OPP | 388 | 580 | 542 | 705 | 5 | 0.6926153531887841 | 0.6157211371479667 |
| SmoothSub-Train | Uniform | 388 | 580 | 542 | 711 | 6 | 0.6152085258351693 | 0.5237803426482672 |
| SmoothSub-Train | Random 1 | 388 | 580 | 542 | 714 | 6 | 0.5835483158041711 | 0.4900139684184235 |
| SmoothSub-Train | Random 2 | 388 | 580 | 542 | 713 | 5 | 0.6262466229858511 | 0.5474849591637784 |
| SmoothSub-Train | Random 3 | 388 | 580 | 542 | 713 | 6 | 0.5870133244254779 | 0.49581510731693107 |

</details>
