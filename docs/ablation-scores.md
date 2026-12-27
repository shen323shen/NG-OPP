# Graph construction ablations

The same 43 inputs appear throughout these tables. [Cluster counts and reassignments](ablation-details.md) gives the reference count and sample size for each row.

[Clustering scores](#clustering-scores) · [Graph sizes](#graph-sizes) · [Weighting and stopping](#weighting-and-stopping)

## Clustering scores

Each cell gives **NMI / ARI** on all samples after assignment. The first two columns compare NG-OPP with deferring all flagged samples. Base, First loss and Full change the stopping rule and use endpoint weights. The final two columns replace endpoint weights with direct affinity on the corresponding graph.

- **Base** keeps the graph before extension.
- **First loss** stops before the first negative or undefined increment.
- **Selected** takes the shortest prefix attaining the largest cumulative score. NG-OPP uses Selected with endpoint weights.
- **Full** takes all eligible candidates.


### Bioinformatics

| Dataset | NG-OPP | No region test | Base | First loss | Full | Direct, first loss | Direct, selected |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| GSE63632 | 0.8600 / 0.7347 | 0.8215 / 0.6674 | 0.8401 / 0.6640 | 0.8609 / 0.7405 | 0.8600 / 0.7347 | 0.8600 / 0.7347 | 0.8518 / 0.6927 |
| GSE234465 | 0.7109 / 0.4615 | 0.7109 / 0.4615 | 0.7109 / 0.4615 | 0.6667 / 0.4211 | 0.6667 / 0.4211 | 0.6667 / 0.4211 | 0.6667 / 0.4211 |
| MILE-60 | 0.8004 / 0.7628 | 0.7444 / 0.6978 | 0.7670 / 0.7285 | 0.8004 / 0.7628 | 0.8004 / 0.7628 | 0.6811 / 0.6073 | 0.6737 / 0.6010 |
| BRCA-mRNA-Train | 0.6364 / 0.5536 | 0.6364 / 0.5536 | 0.6220 / 0.5066 | 0.6735 / 0.5640 | 0.6364 / 0.5536 | 0.6865 / 0.6123 | 0.7153 / 0.6977 |
| Golub-Train | 0.6228 / 0.5319 | 0.6228 / 0.5319 | 0.4052 / 0.2865 | 0.4421 / 0.2888 | 0.6228 / 0.5319 | 0.5020 / 0.4327 | 0.6078 / 0.4822 |
| Ecoli | 0.5702 / 0.3314 | 0.5502 / 0.3167 | 0.5586 / 0.3159 | 0.5858 / 0.3972 | 0.5702 / 0.3314 | 0.6020 / 0.4056 | 0.5666 / 0.3254 |
| Darmanis | 0.6314 / 0.4792 | 0.6599 / 0.5309 | 0.6619 / 0.5151 | 0.6298 / 0.4900 | 0.6200 / 0.4635 | 0.6313 / 0.5400 | 0.6023 / 0.5075 |
| Segerstolpe | 0.6197 / 0.3575 | 0.6041 / 0.3103 | 0.5924 / 0.2821 | 0.6072 / 0.3362 | 0.6195 / 0.3574 | 0.6046 / 0.3188 | 0.6192 / 0.3579 |
| Biase | 0.8737 / 0.8355 | 0.7938 / 0.7387 | 0.8737 / 0.8355 | 0.8737 / 0.8355 | 0.6700 / 0.5655 | 0.7938 / 0.7387 | 0.7938 / 0.7387 |
| Pollen | 0.7960 / 0.6137 | 0.7960 / 0.6137 | 0.8584 / 0.7849 | 0.8206 / 0.7181 | 0.7960 / 0.6137 | 0.7572 / 0.5731 | 0.7572 / 0.5731 |
| RNA-Seq-801 | 0.9402 / 0.8898 | 0.9402 / 0.8898 | 0.9402 / 0.8898 | 0.9402 / 0.8898 | 0.9402 / 0.8898 | 0.9402 / 0.8898 | 0.9402 / 0.8898 |

### Biological measurements

| Dataset | NG-OPP | No region test | Base | First loss | Full | Direct, first loss | Direct, selected |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Dermatology-T004 | 0.8811 / 0.7800 | 0.8971 / 0.8108 | 0.8947 / 0.8065 | 0.8996 / 0.8151 | 0.8811 / 0.7800 | 0.8883 / 0.7945 | 0.8892 / 0.8040 |
| Cardiotocography-Legacy | 0.8814 / 0.6927 | 0.8803 / 0.6890 | 0.8468 / 0.6130 | 0.8817 / 0.6939 | 0.8814 / 0.6927 | 0.8831 / 0.6931 | 0.8982 / 0.7288 |

### Other real data

| Dataset | NG-OPP | No region test | Base | First loss | Full | Direct, first loss | Direct, selected |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Optdigits-Full | 0.9182 / 0.9028 | 0.9171 / 0.9017 | 0.9087 / 0.8873 | 0.9176 / 0.9016 | 0.9185 / 0.9031 | 0.9096 / 0.8931 | 0.9082 / 0.8921 |
| ISOLET-Train | 0.7863 / 0.5202 | 0.7487 / 0.4663 | 0.7962 / 0.5348 | 0.7797 / 0.4912 | 0.7732 / 0.5143 | 0.7484 / 0.4501 | 0.7416 / 0.4415 |
| USPS-Full-Z | 0.8336 / 0.7764 | 0.8290 / 0.7615 | 0.8338 / 0.7705 | 0.8341 / 0.7818 | 0.8337 / 0.7765 | 0.8187 / 0.7578 | 0.8174 / 0.7583 |
| Pendigits-Train | 0.8265 / 0.6963 | 0.8285 / 0.7349 | 0.8074 / 0.6200 | 0.8215 / 0.6974 | 0.8283 / 0.7130 | 0.8473 / 0.7542 | 0.8497 / 0.7610 |
| Soybean-CSV | 0.8169 / 0.5569 | 0.8194 / 0.5637 | 0.8005 / 0.4902 | 0.8049 / 0.5350 | 0.8145 / 0.5773 | 0.8086 / 0.5749 | 0.7891 / 0.5494 |
| Wolves | 0.6451 / 0.5164 | 0.6451 / 0.5164 | 0.6451 / 0.5164 | 0.6451 / 0.5164 | 0.6451 / 0.5164 | 0.6451 / 0.5164 | 0.6451 / 0.5164 |
| Semeion-CSV | 0.7141 / 0.6250 | 0.7159 / 0.6358 | 0.7281 / 0.6567 | 0.7200 / 0.6391 | 0.7122 / 0.6178 | 0.6886 / 0.5752 | 0.6742 / 0.5365 |
| Robot-LP1 | 0.6361 / 0.4482 | 0.6361 / 0.4482 | 0.6701 / 0.4423 | 0.6006 / 0.4228 | 0.6361 / 0.4482 | 0.6054 / 0.4513 | 0.6054 / 0.4513 |
| DBWorld-Stem | 0.5539 / 0.6548 | 0.5539 / 0.6548 | 0.5539 / 0.6548 | 0.5539 / 0.6548 | 0.5539 / 0.6548 | 0.3347 / 0.3814 | 0.2877 / 0.3426 |
| Authorship-Paper | 0.8907 / 0.8462 | 0.8902 / 0.8450 | 0.7868 / 0.6067 | 0.8905 / 0.8456 | 0.8907 / 0.8462 | 0.8892 / 0.8421 | 0.8905 / 0.8456 |
| Hyptis | 0.6153 / 0.5786 | 0.6153 / 0.5786 | 0.4492 / 0.2447 | 0.6153 / 0.5786 | 0.6871 / 0.6624 | 0.4957 / 0.4244 | 0.4957 / 0.4244 |
| Texture-FZ | 0.8569 / 0.7895 | 0.8460 / 0.7510 | 0.8430 / 0.7363 | 0.8450 / 0.7521 | 0.8573 / 0.7853 | 0.8496 / 0.7622 | 0.8368 / 0.7437 |
| Satimage-CSV | 0.5877 / 0.4081 | 0.6141 / 0.4435 | 0.5577 / 0.3342 | 0.5955 / 0.4138 | 0.5894 / 0.4078 | 0.6255 / 0.4709 | 0.6061 / 0.4418 |
| Forest-UCI333 | 0.5601 / 0.4362 | 0.5252 / 0.3709 | 0.5302 / 0.3436 | 0.5112 / 0.3574 | 0.5554 / 0.4070 | 0.5624 / 0.4397 | 0.5496 / 0.4481 |
| Oils | 0.7797 / 0.5723 | 0.7797 / 0.5723 | 0.7557 / 0.5145 | 0.7801 / 0.5748 | 0.7956 / 0.6674 | 0.7797 / 0.5723 | 0.7797 / 0.5723 |
| MSLT-UMAP2 | 0.9690 / 0.9092 | 0.9690 / 0.9092 | 0.9858 / 0.9681 | 0.9803 / 0.9571 | 0.9649 / 0.9019 | 0.9690 / 0.9092 | 0.9803 / 0.9571 |

### Synthetic data

| Dataset | NG-OPP | No region test | Base | First loss | Full | Direct, first loss | Direct, selected |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| CR-DensDiff-5 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| CR-LowNoise-3 | 0.9916 / 0.9966 | 0.9916 / 0.9966 | 0.9930 / 0.9972 | 0.9930 / 0.9972 | 0.9916 / 0.9966 | 0.9909 / 0.9963 | 0.9909 / 0.9963 |
| CR-Cplx-18 | 0.9458 / 0.9028 | 0.9458 / 0.9028 | 0.9305 / 0.8821 | 0.9457 / 0.9029 | 0.9458 / 0.9028 | 0.9415 / 0.8984 | 0.9408 / 0.8973 |
| CR-HighNoise-8 | 0.9926 / 0.9949 | 0.9926 / 0.9949 | 0.9954 / 0.9970 | 0.9956 / 0.9971 | 0.9916 / 0.9940 | 0.9971 / 0.9982 | 0.9955 / 0.9971 |
| Zenodo-5K-8C-4 | 0.8649 / 0.9247 | 0.8649 / 0.9247 | 0.8559 / 0.9194 | 0.8621 / 0.9235 | 0.8648 / 0.9247 | 0.8101 / 0.8330 | 0.8111 / 0.8331 |
| CB120-g2mg-16-20 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 0.9944 / 0.9980 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 1.0000 / 1.0000 |
| CB120-h2mg-16-20 | 0.8735 / 0.9337 | 0.8735 / 0.9337 | 0.8724 / 0.9309 | 0.8662 / 0.9299 | 0.8735 / 0.9337 | 0.8757 / 0.9347 | 0.8783 / 0.9347 |
| UWB-D25 | 0.8699 / 0.8143 | 0.8559 / 0.7990 | 0.8810 / 0.8474 | 0.8673 / 0.8101 | 0.8697 / 0.8137 | 0.8406 / 0.7716 | 0.8430 / 0.7759 |
| UWB-D75 | 0.9077 / 0.8404 | 0.9077 / 0.8404 | 0.9282 / 0.9081 | 0.9068 / 0.8398 | 0.9077 / 0.8404 | 0.8042 / 0.6267 | 0.8032 / 0.6266 |
| UWB-N50 | 0.8056 / 0.7419 | 0.7181 / 0.5555 | 0.8100 / 0.7489 | 0.8069 / 0.7416 | 0.8128 / 0.7561 | 0.7586 / 0.6465 | 0.7471 / 0.6550 |
| Clus-Twonorm-2 | 0.8324 / 0.9032 | 0.8324 / 0.9032 | 0.8200 / 0.8941 | 0.8271 / 0.8994 | 0.8324 / 0.9032 | 0.8355 / 0.9055 | 0.8344 / 0.9048 |
| SmoothSub-Train | 0.6926 / 0.6157 | 0.6926 / 0.6157 | 0.5420 / 0.3876 | 0.5797 / 0.4824 | 0.5877 / 0.4882 | 0.5793 / 0.5572 | 0.5815 / 0.5573 |
| DELTA-50-10-3 | 0.9657 / 0.9230 | 0.9143 / 0.8917 | 0.9169 / 0.7832 | 0.9815 / 0.9576 | 0.9356 / 0.9050 | 0.9991 / 0.9994 | 0.9755 / 0.9403 |
| OSF-3C | 1.0000 / 1.0000 | 1.0000 / 1.0000 | 0.8520 / 0.7876 | 0.8170 / 0.7394 | 1.0000 / 1.0000 | 0.9208 / 0.9004 | 1.0000 / 1.0000 |

## Graph sizes

Entries count distinct undirected edges among retained samples. Each graph uses its own local scales and endpoint ranks. The last column counts samples assigned differently by NG-OPP and Full after one-to-one maximum-overlap matching. Zero indicates identical partitions up to cluster labels.


### Bioinformatics · edges

| Dataset | Base | First loss | NG-OPP | Full | Reassigned |
| :-- | --: | --: | --: | --: | --: |
| GSE63632 | 884 | 1374 | 1526 | 1647 | 0 |
| GSE234465 | 11 | 14 | 11 | 16 | 2 |
| MILE-60 | 167 | 273 | 291 | 304 | 0 |
| BRCA-mRNA-Train | 645 | 1047 | 1194 | 1210 | 0 |
| Golub-Train | 156 | 186 | 236 | 294 | 0 |
| Ecoli | 899 | 1530 | 1707 | 1776 | 0 |
| Darmanis | 6786 | 10025 | 12112 | 12403 | 18 |
| Segerstolpe | 51516 | 101358 | 103416 | 103935 | 1 |
| Biase | 285 | 302 | 333 | 440 | 11 |
| Pollen | 4436 | 5531 | 6668 | 9112 | 0 |
| RNA-Seq-801 | 9324 | 16060 | 17354 | 17557 | 0 |

### Biological measurements · edges

| Dataset | Base | First loss | NG-OPP | Full | Reassigned |
| :-- | --: | --: | --: | --: | --: |
| Dermatology-T004 | 1778 | 3030 | 3376 | 3488 | 0 |
| Cardiotocography-Legacy | 16199 | 27679 | 31335 | 32279 | 0 |

### Other real data · edges

| Dataset | Base | First loss | NG-OPP | Full | Reassigned |
| :-- | --: | --: | --: | --: | --: |
| Optdigits-Full | 51567 | 96204 | 101110 | 101287 | 1 |
| ISOLET-Train | 80682 | 145867 | 156737 | 156942 | 98 |
| USPS-Full-Z | 113304 | 213620 | 224132 | 224394 | 1 |
| Pendigits-Train | 54335 | 102570 | 106738 | 107085 | 527 |
| Soybean-CSV | 2802 | 4182 | 5061 | 5499 | 34 |
| Wolves | 48 | 67 | 71 | 94 | 0 |
| Semeion-CSV | 11428 | 18732 | 22123 | 22292 | 113 |
| Robot-LP1 | 495 | 795 | 905 | 1039 | 0 |
| DBWorld-Stem | 1646 | 1650 | 1651 | 1653 | 0 |
| Authorship-Paper | 9952 | 17288 | 18964 | 19064 | 0 |
| Hyptis | 51 | 85 | 87 | 104 | 1 |
| Texture-FZ | 45616 | 86706 | 90188 | 90369 | 142 |
| Satimage-CSV | 67652 | 129555 | 135019 | 135192 | 175 |
| Forest-UCI333 | 2687 | 5096 | 5321 | 5339 | 53 |
| Oils | 258 | 365 | 398 | 494 | 18 |
| MSLT-UMAP2 | 526 | 554 | 545 | 642 | 2 |

### Synthetic data · edges

| Dataset | Base | First loss | NG-OPP | Full | Reassigned |
| :-- | --: | --: | --: | --: | --: |
| CR-DensDiff-5 | 106728 | 198454 | 210629 | 210826 | 0 |
| CR-LowNoise-3 | 54305 | 101406 | 108327 | 108687 | 0 |
| CR-Cplx-18 | 130121 | 250701 | 257085 | 257324 | 0 |
| CR-HighNoise-8 | 125648 | 234545 | 246438 | 247214 | 2 |
| Zenodo-5K-8C-4 | 75582 | 135190 | 147503 | 147600 | 2 |
| CB120-g2mg-16-20 | 27550 | 52418 | 54147 | 54165 | 0 |
| CB120-h2mg-16-20 | 49216 | 91143 | 96821 | 96851 | 0 |
| UWB-D25 | 9152 | 16586 | 17948 | 18061 | 5 |
| UWB-D75 | 18494 | 34596 | 36108 | 36140 | 0 |
| UWB-N50 | 11459 | 19952 | 22844 | 23205 | 20 |
| Clus-Twonorm-2 | 103307 | 195160 | 203165 | 203201 | 0 |
| SmoothSub-Train | 388 | 600 | 705 | 735 | 31 |
| DELTA-50-10-3 | 110301 | 188307 | 205128 | 220290 | 310 |
| OSF-3C | 366 | 518 | 644 | 712 | 0 |

## Weighting and stopping

Cross-class share is the percentage of total edge weight joining retained samples with different reference labels. Each undirected edge counts once. The first two columns use the same Selected graph and component resolutions. Only the weights change. Reference labels enter the calculation after clustering.

For each metric, the interaction is the change in the benefit of cumulative stopping when endpoint ranks replace direct affinity. A positive value means that the gain from switching from First loss to Selected is larger under endpoint weighting. Differences use unrounded scores.

**Interaction** = (Selected − First loss) with endpoint ranks − (Selected − First loss) with direct affinity.


### Bioinformatics · weights

| Dataset | Direct (%) | Endpoint (%) | NMI interaction | ARI interaction |
| :-- | --: | --: | --: | --: |
| GSE63632 | 20.98 | 16.71 | +0.00730 | +0.03629 |
| GSE234465 | 34.64 | 22.58 | +0.04424 | +0.04049 |
| MILE-60 | 27.97 | 18.91 | +0.00736 | +0.00629 |
| BRCA-mRNA-Train | 18.70 | 14.66 | -0.06580 | -0.09588 |
| Golub-Train | 20.91 | 17.34 | +0.07494 | +0.19361 |
| Ecoli | 21.14 | 20.79 | +0.01975 | +0.01444 |
| Darmanis | 45.52 | 38.18 | +0.03060 | +0.02158 |
| Segerstolpe | 14.39 | 14.37 | -0.00214 | -0.01782 |
| Biase | 16.72 | 7.61 | +0.00000 | +0.00000 |
| Pollen | 40.10 | 24.98 | -0.02457 | -0.10442 |
| RNA-Seq-801 | 0.29 | 0.13 | +0.00000 | +0.00000 |

### Biological measurements · weights

| Dataset | Direct (%) | Endpoint (%) | NMI interaction | ARI interaction |
| :-- | --: | --: | --: | --: |
| Dermatology-T004 | 10.72 | 8.81 | -0.01936 | -0.04468 |
| Cardiotocography-Legacy | 0.82 | 0.67 | -0.01541 | -0.03693 |

### Other real data · weights

| Dataset | Direct (%) | Endpoint (%) | NMI interaction | ARI interaction |
| :-- | --: | --: | --: | --: |
| Optdigits-Full | 3.85 | 2.74 | +0.00201 | +0.00231 |
| ISOLET-Train | 29.81 | 25.76 | +0.01334 | +0.03757 |
| USPS-Full-Z | 8.88 | 6.57 | +0.00072 | -0.00583 |
| Pendigits-Train | 2.70 | 1.77 | +0.00272 | -0.00789 |
| Soybean-CSV | 21.21 | 16.96 | +0.03137 | +0.04746 |
| Wolves | 33.75 | 26.80 | +0.00000 | +0.00000 |
| Semeion-CSV | 26.97 | 20.65 | +0.00851 | +0.02461 |
| Robot-LP1 | 35.26 | 27.84 | +0.03541 | +0.02542 |
| DBWorld-Stem | 47.98 | 38.19 | +0.04701 | +0.03876 |
| Authorship-Paper | 4.51 | 3.10 | -0.00107 | -0.00286 |
| Hyptis | 32.75 | 30.68 | +0.00000 | +0.00000 |
| Texture-FZ | 7.59 | 5.93 | +0.02465 | +0.05581 |
| Satimage-CSV | 15.44 | 13.91 | +0.01157 | +0.02344 |
| Forest-UCI333 | 17.46 | 16.27 | +0.06162 | +0.07040 |
| Oils | 5.83 | 5.68 | -0.00042 | -0.00250 |
| MSLT-UMAP2 | 2.84 | 2.38 | -0.02263 | -0.09578 |

### Synthetic data · weights

| Dataset | Direct (%) | Endpoint (%) | NMI interaction | ARI interaction |
| :-- | --: | --: | --: | --: |
| CR-DensDiff-5 | 0.00 | 0.00 | +0.00000 | +0.00000 |
| CR-LowNoise-3 | 0.56 | 0.70 | -0.00140 | -0.00058 |
| CR-Cplx-18 | 2.09 | 1.65 | +0.00075 | +0.00096 |
| CR-HighNoise-8 | 0.73 | 0.96 | -0.00138 | -0.00113 |
| Zenodo-5K-8C-4 | 16.27 | 14.66 | +0.00171 | +0.00114 |
| CB120-g2mg-16-20 | 0.14 | 0.11 | +0.00000 | +0.00000 |
| CB120-h2mg-16-20 | 0.60 | 0.68 | +0.00468 | +0.00377 |
| UWB-D25 | 10.15 | 5.33 | +0.00018 | -0.00013 |
| UWB-D75 | 16.93 | 7.95 | +0.00189 | +0.00067 |
| UWB-N50 | 13.90 | 7.90 | +0.01018 | -0.00823 |
| Clus-Twonorm-2 | 8.08 | 7.47 | +0.00640 | +0.00456 |
| SmoothSub-Train | 22.75 | 19.65 | +0.11064 | +0.13330 |
| DELTA-50-10-3 | 12.14 | 10.45 | +0.00777 | +0.02452 |
| OSF-3C | 0.00 | 0.00 | +0.10378 | +0.16095 |
