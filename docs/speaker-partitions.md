# Chinese speech clustering

All ten settings used the same two-dimensional UMAP coordinates for the Chinese MSLT subset published by [Peng et al. (2022)](https://doi.org/10.1038/s41467-022-33136-9). The 200 rows comprise ten utterances from each of 20 speakers. The waveform and 31 cepstral coefficients in the paper illustrate the recordings. The clustering input consists of the two coordinates per utterance.

## Scores and counts

NMI and ARI compare the full partition with the speaker labels. A one-to-one match between clusters and speakers maximizes the number of matched utterances. Surplus clusters remain unmatched. K denotes the number of clusters in the output. WANN-DPC and JSSC received K = 20 as input. Both CDC settings used a ratio of 0.53.

| Method | K | NMI | ARI | Matched | Unmatched |
|:--|--:|--:|--:|--:|--:|
| NG-OPP | 19 | 0.9690 | 0.9092 | 187 | 13 |
| CDC (k = 7) | 20 | 0.9693 | 0.9206 | 192 | 8 |
| Gauging-δ | 21 | 0.9690 | 0.8971 | 182 | 18 |
| CDC (k = 4) | 26 | 0.9272 | 0.7700 | 155 | 45 |
| WANN-DPC | 20 | 0.9890 | 0.9779 | 198 | 2 |
| Gravity | 14 | 0.9050 | 0.6617 | 140 | 60 |
| JSSC | 20 | 0.8564 | 0.6338 | 132 | 68 |
| LDCC | 8 | 0.7563 | 0.3343 | 80 | 120 |
| Torque | 5 | 0.6346 | 0.2158 | 50 | 150 |
| DPC-MFP | 3 | 0.5044 | 0.1424 | 30 | 170 |

## Reading the partitions

NG-OPP and Gauging-δ have the same NMI to four decimal places. They assign the ten utterances from speaker 14 differently. NG-OPP groups nine with cluster 4 and one with cluster 20. Gauging-δ places all ten in cluster 14.

The tables give all ten partitions, including the five shown only by score in the main figure. Each row lists the ten utterances of one reference speaker in input order. Each character stands for one output cluster. The matching used for the figure assigns A through T to speakers 1 through 20 and U through Z to additional clusters. For example, N denotes the cluster matched to speaker 14. Letters identify clusters within a column. Read down a column to recover all 200 assignments for a method.

### Methods shown as maps

| Speaker | NG-OPP | CDC (k = 7) | Gauging-δ | CDC (k = 4) | WANN-DPC |
|--:|:--|:--|:--|:--|:--|
| 1 | `AAAAAAAAAA` | `AAAAAAAAAA` | `AAAAAAAAAA` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 2 | `BBBLBBBBBB` | `BLLLBBBBBB` | `BLLLBBBBBB` | `BBBBBBBBBB` | `BBBLBBBBBB` |
| 3 | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` | `HHHCHHHCHH` | `CCCCCCCCCC` |
| 4 | `DDDDDDDDDD` | `DDDDDDDDDD` | `DDDDDDDDDD` | `DDDDDDDDDD` | `DDDDDDDDDD` |
| 5 | `EEEEEEEEEE` | `EEEEEEEEEE` | `EEEEEEEEEE` | `TTTETEEEEE` | `EEEEEEEEEE` |
| 6 | `FFFFFFFFFF` | `FFFFFFFFFF` | `FFFFFFFFFF` | `FFUUFFFFUF` | `FFFFFFFFFF` |
| 7 | `GGGGGGGGGG` | `GGGGGGGGGG` | `GGGGGGGGGG` | `GGGGGGGGGG` | `GGGGGGGGGG` |
| 8 | `HHHCCHHHHH` | `HHHCCHHHHH` | `HHHHHHHHHH` | `HHHHHHHHHH` | `HHHHHHHHHH` |
| 9 | `IIIIIIIIII` | `IIIIIIIIII` | `IIIIIIIIII` | `IIIIIIIIII` | `IIIIIIIIII` |
| 10 | `JJJJJJJJJJ` | `JJJJJJJJJJ` | `JJJJJTJJJJ` | `JJVJVJVVJJ` | `JJJJJJJJJJ` |
| 11 | `KKKKKKKKKK` | `KKKKKKKKKK` | `KKKKKKKKKK` | `KKKKKKKKKK` | `KKKKKKKKKK` |
| 12 | `LLLLLLLLLL` | `LLLLLLLLLL` | `LLLLLLLLLL` | `WBBLLLWBBL` | `LLLLLLLLLL` |
| 13 | `MMMMMMMMMM` | `MMMMMMMMMM` | `MMMMMUUUMU` | `MMMMMXXXMX` | `MMMMMMMMMM` |
| 14 | `DDDDDDTDDD` | `NTNNNTTNNN` | `NNNNNNNNNN` | `NNNNNNNNNN` | `NNNNNNTNNN` |
| 15 | `OOOOOOOOOO` | `OOOOOOOOOO` | `OOOOOOOOOO` | `OYOOOOYOOY` | `OOOOOOOOOO` |
| 16 | `PPPPPPPPPP` | `PPPPPPPPPP` | `PPPPPPPPPP` | `PPPPPPPPPP` | `PPPPPPPPPP` |
| 17 | `QQQQQQQQQQ` | `QQQQQQQQQQ` | `QQQQQQQQQQ` | `QQQQQQQQQQ` | `QQQQQQQQQQ` |
| 18 | `RRRRRRRRRR` | `RRRRRRRRRR` | `RRRRRRRRRR` | `RRRZZRRRZR` | `RRRRRRRRRR` |
| 19 | `SSSSSSSSSS` | `SSSSSSSSSS` | `SSSSSSSSSS` | `SSSSSSSSSS` | `SSSSSSSSSS` |
| 20 | `TTTTTTTTTT` | `TTTTTTTTTT` | `NNNNNNNNNN` | `NNNNNNNNNN` | `TTTTTTTTTT` |

### Methods shown by score

| Speaker | Gravity | JSSC | LDCC | Torque | DPC-MFP |
|--:|:--|:--|:--|:--|:--|
| 1 | `AAAAAAAAAA` | `AAAAAAAAAA` | `AAAAAAAAAA` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 2 | `BBBBBBBBBB` | `BBFFBBBBFB` | `BBBBBBBBBB` | `BBBBBBBBBB` | `BBBBBBBBBB` |
| 3 | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` |
| 4 | `DDDDDDDDDD` | `DDDDDDDDDD` | `DDDDDDDDDD` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 5 | `EEEEEEEEEE` | `EEEEEEEEEE` | `BBBBBBBBBB` | `BBBBBBBBBB` | `BBBBBBBBBB` |
| 6 | `FFFFFFFFFF` | `FBBBFBFFBF` | `BBBBBBBBBB` | `BBBBBBBBBB` | `BBBBBBBBBB` |
| 7 | `GGGGGGGGGG` | `MGMGGGGGMG` | `GGGGGGGGGG` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 8 | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` |
| 9 | `IIIIIIIIII` | `IIIIIIIIII` | `IIIIIIIIII` | `IIIIIIIIII` | `BBBBBBBBBB` |
| 10 | `JJJJJJJJJJ` | `TJTJOTJJJJ` | `JJJJJJJJJJ` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 11 | `KKKKKKKKKK` | `KKKKKKKKKK` | `KKKKKKKKKK` | `KKKKKKKKKK` | `BBBBBBBBBB` |
| 12 | `BBBBBBBBBB` | `LLLLLLLLLL` | `BBBBBBBBBB` | `BBBBBBBBBB` | `BBBBBBBBBB` |
| 13 | `MMMMMMMMMM` | `DDDDDDDSDS` | `DDDDDDDDDD` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 14 | `DJDDDJJDDD` | `SNSSSNNSSS` | `DDDDDDDDDD` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 15 | `OOOOOOOOOO` | `EEEEEEAEEE` | `BBBBBBBBBB` | `BBBBBBBBBB` | `BBBBBBBBBB` |
| 16 | `BBBBBBBBBB` | `LLLLTLLTLL` | `BBBBBBBBBB` | `BBBBBBBBBB` | `BBBBBBBBBB` |
| 17 | `QQQQQQQQQQ` | `QQQQQQQQQQ` | `CCCCCCCCCC` | `CCCCCCCCCC` | `CCCCCCCCCC` |
| 18 | `RRRRRRRRRR` | `RRRRRRRRRR` | `IIIIIIIIII` | `IIIIIIIIII` | `BBBBBBBBBB` |
| 19 | `DDDDDDDDDD` | `SSSSSSSSSS` | `DDDDDDDDDD` | `AAAAAAAAAA` | `AAAAAAAAAA` |
| 20 | `JJJJJJJJJJ` | `NTHNTJPJTT` | `DDDDDDDDDD` | `AAAAAAAAAA` | `AAAAAAAAAA` |

## CDC neighborhood sensitivity

The CDC ratio stays at 0.53 as the neighborhood size k increases. The published speech setting uses k = 7.

| k | K | NMI | ARI | Matched | Unmatched |
|--:|--:|--:|--:|--:|--:|
| 4 | 26 | 0.9272 | 0.7700 | 155 | 45 |
| 5 | 24 | 0.9508 | 0.8713 | 180 | 20 |
| 6 | 25 | 0.9503 | 0.8781 | 178 | 22 |
| 7 | 20 | 0.9693 | 0.9206 | 192 | 8 |
| 8 | 20 | 0.9629 | 0.8827 | 181 | 19 |
| 9 | 20 | 0.9684 | 0.9001 | 183 | 17 |
| 10 | 23 | 0.9563 | 0.8752 | 179 | 21 |
