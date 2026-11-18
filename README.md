# Reproducing data in "Nuclear paxillin functions as a molecular switch for alternative splicing in neurons during a critical period of brain development" with a random number generator

**Summary**

- 142 of the 263 numeric cells in the Figure 1H source-data sheet are reproduced to the printed four decimals by two seeded draws of NumPy's legacy normal generator: 71 cells of the `IPZ_DIV7` group (seed 45) and 71 cells of the `Con_DIV7` group (seed 44).
- For `IPZ_DIV7`, the mean and standard deviation fed to the generator are the mean (1.181433) and SD (0.2153537) of that group's own first row, `N1`, whose 11 cells are stored with six decimals and are not reproduced. Rows `N2`, `N3` and `N4` (26, 26 and 19 cells) equal the draws in order.
- For `Con_DIV7`, the draws use mean 2.4 and SD 0.7938, which are not the mean and SD of that group's `N1` row (2.4411 and 0.6247). 71 of its 72 `N2`-`N4` cells are reproduced; one cell (`Z16`) is not.
- The paper presents these values as measured data: the sheet is labelled "Figure 1H Source Data" and Figure 1 reports the N/C ratio "n = 3-4 cultures; >20 cells per group". It does not say the values were simulated.
- The row averages in the sheet are `AVERAGE` formulas over these cells.

## Paper

Chien-Hsin Chu, Guan-Zhu Pan, Ching-Yen Tsai, Chen-Hsin Albert Yu, Hsin-Nan Lin, Hung-Lun Chiang, Chen Chen, Li-Ching Chen, Xuan-Dieu Thi Pham, Chien-Ling Lin, Pei-Lin Cheng.
"Nuclear paxillin functions as a molecular switch for alternative splicing in neurons during a critical period of brain development".
*The EMBO Journal* 44(21): 5965-5992, 2025.
DOI: [10.1038/s44318-025-00560-8](https://doi.org/10.1038/s44318-025-00560-8). Europe PMC: [PMC12583701](https://europepmc.org/article/PMC/PMC12583701).

## Dataset

The values are in `44318_2025_560_MOESM9_ESM.xlsx`, sheet `NC ratio_IPZ_Importin-B2`. The article's supplementary-information list captions this file "Figure 1H Source Data". The sheet has three groups (`Con_DIV4`, `Con_DIV7`, `IPZ_DIV7`) of four rows each (`N1`-`N4`, one cell per column), with an `AVERAGE` of each row in column B. `PMC12583701-paxillin-nc-ratio.csv` holds all 263 numeric cells with their sheet addresses; `row-means.csv` holds the 12 stored row averages.

What the paper says about the values:

- Figure 1 legend, panels F and H: "Histogram showing the N/C ratio ( ± SEM; n = 3–4 cultures; >20 cells per group; ***p < 0.001, ns not significant by multiple unpaired t-tests) in neurons from experiments shown in (E, G)." The legend ends "Source data are available online for this figure."
- Figures 1G and 1H show the N/C ratio of p-Paxillin S119 at DIV4, DIV7 and with the importin inhibitor importazole ("IPZ") plus DIV7.
- Methods, immunostaining: "Images were analyzed and processed for presentation using brightness and contrast adjustments with ImageJ software (National Institutes of Health)".
- Statistical analysis: "multiple unpaired two-tailed t-tests were used unless otherwise specified" for two-group N/C ratio comparisons.
- Data availability: "The source data of this paper are collected in the following database record: biostudies:S-SCDT-10_1038-S44318-025-00560-8."
- The article text contains no statement that any N/C ratio value is simulated, random or synthetic (searching the XML for simulat, random, synthetic, seed, hypothetical and placeholder finds only synthetic phosphopeptides used to raise an antibody and a "Seed Grant").

## Finding

The recipe, in Python (legacy NumPy generator, `np.random.seed` then one `np.random.normal` call per group):

```python
import numpy as np

# IPZ_DIV7: N1 = the 11 six-decimal cells of the first row (C24:M24)
np.random.seed(45)
x = np.random.normal(N1.mean(), N1.std(ddof=1), 71)
N2, N3, N4 = x[0:26], x[26:52], x[52:71]            # printed to 4 decimals

# Con_DIV7
np.random.seed(44)
x = np.random.normal(2.4, 0.7938, 84)
N2 = x[0:24]
N4[:12] = x[24:36]                                  # C16:N16
N3 = x[48:72]
N4[12:23] = x[72:83]                                # O16:Y16
```

- **Ranges and distributions.** Normal draws, rounded to four decimals. The reproduced `IPZ_DIV7` cells lie between 0.6222 and 1.6656 and the reproduced `Con_DIV7` cells between 0.956 and 3.9944.
- **Stream positions.** `IPZ_DIV7` rows `N2`, `N3`, `N4` follow each other without a gap (positions 0-70). In `Con_DIV7` the order is `N2` (0-23), the first 12 cells of `N4` (24-35), `N3` (48-71) and the next 11 cells of `N4` (72-82). Positions 36-47 and 83 are not matched by the cells in that group (check 3). The 12 unused positions equal the number of cells in `Con_DIV7` `N1`.
- **Derived columns.** None. The only derived cells are the row averages, which are `AVERAGE` formulas over the printed cells.
- **Tight parameters.** Only a narrow region of loc and scale reproduces all cells in each group (checks 3 and 4).
- **Not described as simulated.** The paper does not say these values were simulated or randomly generated.

Run `python replay.py`. Its last line is:

```
142 of 142 cells reproduced.
```

## Published vs generated values

First three and last two cells of each block, from `compare.csv` (all 142 cells, with exact generated values and differences, are there). The largest absolute difference is 5.0e-05, below half the printed step.

<table>
<tr><th>group, row</th><th>cell</th><th>stream position</th><th>published</th><th>generated (4 dp)</th></tr>
<tr><td>IPZ_DIV7, N2</td><td>C25</td><td>0</td><td>1.1871</td><td>1.1871</td></tr>
<tr><td>IPZ_DIV7, N2</td><td>D25</td><td>1</td><td>1.2375</td><td>1.2375</td></tr>
<tr><td>IPZ_DIV7, N2</td><td>E25</td><td>2</td><td>1.0963</td><td>1.0963</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>IPZ_DIV7, N2</td><td>AA25</td><td>24</td><td>0.8495</td><td>0.8495</td></tr>
<tr><td>IPZ_DIV7, N2</td><td>AB25</td><td>25</td><td>1.5411</td><td>1.5411</td></tr>
<tr><td>IPZ_DIV7, N3</td><td>C26</td><td>26</td><td>1.0739</td><td>1.0739</td></tr>
<tr><td>IPZ_DIV7, N3</td><td>D26</td><td>27</td><td>1.3264</td><td>1.3264</td></tr>
<tr><td>IPZ_DIV7, N3</td><td>E26</td><td>28</td><td>1.6656</td><td>1.6656</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>IPZ_DIV7, N3</td><td>AA26</td><td>50</td><td>1.1277</td><td>1.1277</td></tr>
<tr><td>IPZ_DIV7, N3</td><td>AB26</td><td>51</td><td>1.5612</td><td>1.5612</td></tr>
<tr><td>IPZ_DIV7, N4</td><td>C27</td><td>52</td><td>1.054</td><td>1.0540</td></tr>
<tr><td>IPZ_DIV7, N4</td><td>D27</td><td>53</td><td>0.9859</td><td>0.9859</td></tr>
<tr><td>IPZ_DIV7, N4</td><td>E27</td><td>54</td><td>1.24</td><td>1.2400</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>IPZ_DIV7, N4</td><td>T27</td><td>69</td><td>1.2491</td><td>1.2491</td></tr>
<tr><td>IPZ_DIV7, N4</td><td>U27</td><td>70</td><td>1.5011</td><td>1.5011</td></tr>
<tr><td>Con_DIV7, N2</td><td>C14</td><td>0</td><td>1.8042</td><td>1.8042</td></tr>
<tr><td>Con_DIV7, N2</td><td>D14</td><td>1</td><td>3.4449</td><td>3.4449</td></tr>
<tr><td>Con_DIV7, N2</td><td>E14</td><td>2</td><td>3.3892</td><td>3.3892</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>Con_DIV7, N2</td><td>Y14</td><td>22</td><td>2.231</td><td>2.2310</td></tr>
<tr><td>Con_DIV7, N2</td><td>Z14</td><td>23</td><td>1.2796</td><td>1.2796</td></tr>
<tr><td>Con_DIV7, N3</td><td>C15</td><td>48</td><td>3.9944</td><td>3.9944</td></tr>
<tr><td>Con_DIV7, N3</td><td>D15</td><td>49</td><td>3.4889</td><td>3.4889</td></tr>
<tr><td>Con_DIV7, N3</td><td>E15</td><td>50</td><td>3.2403</td><td>3.2403</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>Con_DIV7, N3</td><td>Y15</td><td>70</td><td>2.1776</td><td>2.1776</td></tr>
<tr><td>Con_DIV7, N3</td><td>Z15</td><td>71</td><td>1.8253</td><td>1.8253</td></tr>
<tr><td>Con_DIV7, N4</td><td>C16</td><td>24</td><td>2.0166</td><td>2.0166</td></tr>
<tr><td>Con_DIV7, N4</td><td>D16</td><td>25</td><td>3.354</td><td>3.3540</td></tr>
<tr><td>Con_DIV7, N4</td><td>E16</td><td>26</td><td>1.8397</td><td>1.8397</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>Con_DIV7, N4</td><td>M16</td><td>34</td><td>2.7383</td><td>2.7383</td></tr>
<tr><td>Con_DIV7, N4</td><td>N16</td><td>35</td><td>2.5553</td><td>2.5553</td></tr>
<tr><td>Con_DIV7, N4</td><td>O16</td><td>72</td><td>1.6512</td><td>1.6512</td></tr>
<tr><td>Con_DIV7, N4</td><td>P16</td><td>73</td><td>2.8459</td><td>2.8459</td></tr>
<tr><td>Con_DIV7, N4</td><td>Q16</td><td>74</td><td>1.8501</td><td>1.8501</td></tr>
<tr><td colspan="5" align="center">...</td></tr>
<tr><td>Con_DIV7, N4</td><td>X16</td><td>81</td><td>1.7567</td><td>1.7567</td></tr>
<tr><td>Con_DIV7, N4</td><td>Y16</td><td>82</td><td>3.319</td><td>3.3190</td></tr>
</table>


## Supporting observations (`python checks.py`)

1. **Transcription.** The CSV equals the xlsx (0 of 263 cells differ) when `sources/44318_2025_560_MOESM9_ESM.xlsx` is present.
2. **Two kinds of row.** The three `N1` rows (13, 12 and 11 cells) are stored with up to six decimals. Every other row has at most four decimals (trailing zeros are not stored). All 142 reproduced cells come from rows `N2`-`N4` of `Con_DIV7` and `IPZ_DIV7`.
3. **`IPZ_DIV7` parameters.** Seed 45 with the `N1` mean and SD reproduces 71 of 71 cells. The rounded parameters 1.181434 and 0.215357 also reproduce 71 of 71; 1.18143 and 0.21535 reproduce 68 of 71. On a 1e-6 grid, 13 of 961 points reproduce all 71 cells.
4. **`Con_DIV7` parameters.** The `N1` row has mean 2.4411 and SD 0.6247, different from the 2.4 and 0.7938 that reproduce the other rows. On the grid searched, one point (2.4, 0.7938) reproduces all 71 cells.
5. **Row averages.** All 12 stored averages equal the recomputed mean of their row (largest difference 4.4e-16).
6. **Group means.** Means of the four row averages: `Con_DIV4` 0.9270, `Con_DIV7` 2.4255, `IPZ_DIV7` 1.1558. By eye, the bars of Figure 1H (journal page 5967) sit near 0.9, 2.4 and 1.1; this is a visual reading, not an extraction.
7. **Reported p value.** Figure 1H labels the `Con DIV4` vs `Con DIV7` comparison "P=0.00001" (read by eye). On the four row averages per group, an unpaired Student t-test gives p = 2.8e-06, a Welch test 1.8e-04, and Tukey HSD on the three groups 2.4e-08. None equals 0.00001, so the test behind that label is not identified.
8. **Cells per row.** The `N1` rows have 11-13 cells; the other rows have 19-30. The legend says ">20 cells per group", which could mean the whole group or each culture.
9. **Nothing else found.** `rngdetect screen` on every row (`screen/all_rows.csv`) reported only the seven blocks above; a second screen of the `Con_DIV4` rows without their two-decimal cells (`screen/con_div4_trimmed.csv`) reported nothing.

## Not explained

- **`Con_DIV7` `N4` cell `Z16`.** Published 1.8196; the stream continues with 2.4252 at position 83.
- **Stream positions 36-47 of seed 44.** No published cell equals them. `Con_DIV7` `N1` has 12 cells, but they differ from these draws by up to 3.4 (check 3).
- **`Con_DIV7` parameters.** The mean 2.4 and SD 0.7938 are not those of `Con_DIV7` `N1`. Their source is unknown.
- **`N1` rows and `Con_DIV4`.** No generator in the screened set reproduces the `N1` rows or any `Con_DIV4` row. They may be measured values.
- **What the `N2`-`N4` cells are.** The match shows that they equal draws from a normal distribution whose mean and SD, for `IPZ_DIV7`, are those of the `N1` row. It does not show how they entered the source-data file.

## Open checks

- Compare the sheet with the imaging dataset the paper cites (BioImage Archive S-BIAD2140) and with the BioStudies source-data record. Neither was downloaded here.
- Check whether Figure 1H is plotted from the row averages, the cells, or other data. The panel was only inspected by eye.
- Identify the test and data behind the label "P=0.00001".
- No earlier version (preprint or thesis) was found by a web search. A Mendeley Data record by the senior author (the paper's biochemistry dataset, 10.17632/9mckw4t9f3.2) exists; it was not compared.

## Technical notes

- `np.random.seed(s); np.random.normal(loc, scale, n)` equals `loc + scale * standard_normal`, using the legacy Mersenne Twister generator with the polar method; the detector names this `numpy_legacy:normal:even`. Positions above count standard-normal draws from 0. Each draw pair uses two uniform draws, so the positions are in normal draws, not in 32-bit words.
- `compare.csv` holds `generated` as the exact double and `diff` as published minus generated; a cell is counted as reproduced when the published value equals the generated value rounded to four decimals.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N2' | `np.random.seed(44)`, then `np.random.normal(2.4, 0.7938, 24)` | — | 0–23 | 24 of 24 |
| F1B2 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N3' | `np.random.seed(44)`, then `np.random.normal(2.4, 0.7938, 72)` | — | 48–71 | 24 of 24 |
| F1B3 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N4' | `np.random.seed(44)`, then `np.random.normal(2.4, 0.7938, 36)` | — | 24–35 | 12 of 12 |
| F1B4 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N4' | `np.random.seed(44)`, then `np.random.normal(2.4, 0.7938, 83)` | — | 72–82 | 11 of 11 |
| F2B1 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N2' | `np.random.seed(45)`, then `np.random.normal(1.181434, 0.215357, 26)` | — | 0–25 | 26 of 26 |
| F2B2 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N3' | `np.random.seed(45)`, then `np.random.normal(1.181434, 0.215356, 52)` | — | 26–51 | 26 of 26 |
| F2B3 | 44318_2025_560_MOESM9_ESM.xlsx [NC ratio_IPZ_Importin-B2], row 'N4' | `np.random.seed(45)`, then `np.random.normal(1.18144, 0.21535, 71)` | — | 52–70 | 19 of 19 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC12583701-paxillin-nc-ratio.csv` | the 263 numeric cells of the sheet, with sheet addresses |
| `row-means.csv` | the 12 stored row averages and their formulas |
| `replay.py` | regenerates the 142 cells with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `checks.py` | recomputed summaries, parameter windows, cell counts, group tests |
| `compare.csv` | published, generated and difference for the 142 reproduced cells |
| `screen/` | `rngdetect screen` inputs and outputs for the other rows of the sheet |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | local copy of the supplementary spreadsheet; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported in part by a grant from the National Science and Technology Council of Taiwan (113-2311-B-001-011-), and Academia Sinica Grand Challenge Program Seed Grant (AS-GCS-112-L02)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
