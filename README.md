# Reproducing data in "Salmonella exploits LRRK2-dependent plasma membrane dynamics to invade host cells" with a random number generator

## Summary

- Seven columns of the paper's Source Data (Supplementary Fig. 7d and 10h, the areas of individual "invasion ruffles" measured in electron micrographs) each begin with 15 values equal to `a + b * z`, where `z` is NumPy's seeded standard-normal stream (`RandomState(0)`).
- 92 of the 105 cells in rows 1-15 equal the generated value at all 7 printed decimals. The other 13 cells equal the generated value plus or minus a whole multiple of 10 (for example +60), with the generated decimals intact.
- The paper presents the cells as measurements: ruffle areas "manually drawn" in micrographs from "three independent experiments". It does not mention simulated or generated values.
- The sheets' Mean and SD rows, and the p-value `p=0.1056` of Supplementary Fig. 10h, are computed over all 30 rows, so they include the generated cells and the 13 altered ones. Rows 16-30 of every column (105 cells) do not match any generator we tried.

## Paper

Zhu H., Sydor A. M., Yan B.-R., Li R., Boniecki M. T., Lyons C., Cygler M., Muise A. M., Maxson M. E., Grinstein S., Raught B., Brumell J. H. "Salmonella exploits LRRK2-dependent plasma membrane dynamics to invade host cells". *Nature Communications* 16, 2329 (2025). DOI: [10.1038/s41467-025-57453-x](https://doi.org/10.1038/s41467-025-57453-x). Europe PMC: [PMC11890592](https://europepmc.org/article/PMC/PMC11890592).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The article has no data table; the values are in its Source Data workbook `41467_2025_57453_MOESM4_ESM.xlsx`. Two sheets are involved (transcribed here to `suppl_fig7d.csv` and `suppl_fig10h.csv`, all 30 rows each):

- Sheet "Supp Figure 7", panel s7d: ruffle area (µm²) of 30 cells, in WT and *TLR4* KO Henle 407 cells with and without LPS pretreatment (columns `WT -`, `WT +`, `TLR4 KO -`, `TLR4 KO +`).
- Sheet "Supp Figure 10", panel s10h: ruffle area of 30 cells for `DMSO`, `+ Yoda1` and `+ GsMTx4` pretreatment.

What the paper says about these measurements:

- Results: "LPS treatment for 30 min led to disruption of RAB10+ membrane reservoirs (Supplementary Fig. 7a, b) and reduced the size of invasion ruffles induced by WT STm (Supplementary Fig. 7c, d)." and "In contrast, pretreatment with the PIEZO1 activator Yoda1 was sufficient to inhibit ruffle formation".
- Methods, Scanning electron microscopy: "the individual invasion ruffle ROIs (containing one or more bacteria) were manually drawn for area measurements. At least 10 invasion ruffles were counted in each condition and repeated for three independent experiments (At least 30 invasion ruffles in total for each condition)."
- The Supplementary Information legends (MOESM1, Supplementary Fig. 7 and 10) repeat "Data shown are means ± S.D. for three independent experiments", say that "two-way ANOVA" (7d) or "one-way ANOVA" (10h) gave the P values, and plot every value as a dot (about 30 per column in the figure).
- Statistics: "Statistical analyzes were conducted using GraphPad Prism v9.0."
- Data availability: "All data needed to evaluate the conclusions in the manuscript are present in the paper or the supplementary materials. Source data are provided with this paper."

## Finding

The first 15 rows of each of seven columns come from one seeded stream:

```python
import numpy as np
np.random.seed(0)
np.random.random()                  # one uniform draw first: see Technical notes
z = np.random.standard_normal(205)  # same numbers as np.random.normal(0, 1, 205)

WT_minus      = 120 + 20 * z[10:25]     # = np.random.normal(120, 20, 15), 10 draws in
TLR4KO_minus  = 124 + 15 * z[55:70]
TLR4KO_plus   = 118 + 15 * z[70:85]
DMSO          = 115 + 15 * z[115:130]
GsMTx4        = 114 + 15 * z[130:145]
Yoda1         =  78 + 10 * z[145:160]
WT_plus       =  68 + 10 * z[190:205]
```

- Each column is a normal distribution with a whole-number mean and SD (for example mean 120, SD 20), 15 values, printed to 7 decimals.
- The columns sit at stream positions 10, 55, 70, 115, 130, 145 and 190, every one 10 mod 15. Stream positions 25-54, 85-114 and 160-189 (90 draws, six blocks of 15) are not in the workbook under any scale we tried.
- 92 cells reproduce exactly. 13 cells (listed below) differ from the generated value by a whole multiple of 10 and are not counted as reproduced.
- The summary rows (`=AVERAGE(H6:H35)`, `=STDEV(H6:H35)` and so on) cover all 30 rows.
- The paper does not say the values were simulated.

Run `python replay.py`; it writes `compare.csv` and ends with:

```
92 of 92 claimed cells reproduced exactly at the printed precision (13 further cells differ from the generated value by an exact multiple of 10; see compare.csv).
```

## Published vs generated values

Reproduced cells (the first two and last two cells of each column; all 105 cells are in `compare.csv`):

<table>
<tr><th>panel</th><th>column</th><th>cell #</th><th>published</th><th>generated</th></tr>
<tr><td>7d</td><td>WT -</td><td>1</td><td>129.6862431</td><td>129.6862431</td></tr>
<tr><td>7d</td><td>WT -</td><td>2</td><td>131.5828096</td><td>131.5828096</td></tr>
<tr><td>7d</td><td>WT -</td><td>14</td><td>150.2878257</td><td>150.2878257</td></tr>
<tr><td>7d</td><td>WT -</td><td>15</td><td>113.338852</td><td>113.338852</td></tr>
<tr><td>7d</td><td>TLR4 KO -</td><td>1</td><td>118.5021409</td><td>118.5021409</td></tr>
<tr><td>7d</td><td>TLR4 KO -</td><td>2</td><td>140.7956794</td><td>140.7956794</td></tr>
<tr><td>7d</td><td>TLR4 KO -</td><td>14</td><td>133.2970159</td><td>133.2970159</td></tr>
<tr><td>7d</td><td>TLR4 KO -</td><td>15</td><td>150.8675269</td><td>150.8675269</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>1</td><td>120.5650066</td><td>120.5650066</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>2</td><td>92.1149297</td><td>92.1149297</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>14</td><td>104.4282076</td><td>104.4282076</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>15</td><td>145.655373</td><td>145.655373</td></tr>
<tr><td>7d</td><td>WT +</td><td>1</td><td>78.4798222</td><td>78.4798222</td></tr>
<tr><td>7d</td><td>WT +</td><td>2</td><td>70.4995754</td><td>70.4995754</td></tr>
<tr><td>7d</td><td>WT +</td><td>14</td><td>70.4163481</td><td>70.4163481</td></tr>
<tr><td>7d</td><td>WT +</td><td>15</td><td>69.0393591</td><td>69.0393591</td></tr>
<tr><td>10h</td><td>DMSO</td><td>1</td><td>142.9536298</td><td>142.9536298</td></tr>
<tr><td>10h</td><td>DMSO</td><td>2</td><td>134.3706688</td><td>134.3706688</td></tr>
<tr><td>10h</td><td>DMSO</td><td>14</td><td>114.3137785</td><td>114.3137785</td></tr>
<tr><td>10h</td><td>DMSO</td><td>15</td><td>115.7484762</td><td>115.7484762</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>1</td><td>99.9670432</td><td>99.9670432</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>2</td><td>118.3108148</td><td>118.3108148</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>14</td><td>94.6341232</td><td>94.6341232</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>15</td><td>104.0834365</td><td>104.0834365</td></tr>
<tr><td>10h</td><td>+ Yoda1</td><td>1</td><td>66.1980898</td><td>66.1980898</td></tr>
<tr><td>10h</td><td>+ Yoda1</td><td>2</td><td>79.9764264</td><td>79.9764264</td></tr>
<tr><td>10h</td><td>+ Yoda1</td><td>14</td><td>62.4397632</td><td>62.4397632</td></tr>
<tr><td>10h</td><td>+ Yoda1</td><td>15</td><td>77.4553516</td><td>77.4553516</td></tr>
</table>

The 13 cells that differ by a whole multiple of 10 (the generated value is shown rounded to 7 decimals; the published value keeps the same decimals):

<table>
<tr><th>panel</th><th>column</th><th>cell #</th><th>published</th><th>generated</th><th>published &minus; generated</th></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>6</td><td>115.326397</td><td>125.326397</td><td>-10</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>8</td><td>93.7174562</td><td>123.7174562</td><td>-30</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>11</td><td>103.1238109</td><td>123.1238109</td><td>-20</td></tr>
<tr><td>7d</td><td>TLR4 KO +</td><td>13</td><td>111.8787613</td><td>131.8787613</td><td>-20</td></tr>
<tr><td>7d</td><td>WT +</td><td>3</td><td>128.4690446</td><td>68.4690446</td><td>+60</td></tr>
<tr><td>7d</td><td>WT +</td><td>7</td><td>110.6232219</td><td>80.6232219</td><td>+30</td></tr>
<tr><td>7d</td><td>WT +</td><td>10</td><td>85.038996</td><td>65.038996</td><td>+20</td></tr>
<tr><td>7d</td><td>WT +</td><td>13</td><td>31.9230806</td><td>71.9230806</td><td>-40</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>8</td><td>117.6870277</td><td>107.6870277</td><td>+10</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>10</td><td>128.5386984</td><td>108.5386984</td><td>+20</td></tr>
<tr><td>10h</td><td>+ GsMTx4</td><td>12</td><td>121.7266856</td><td>101.7266856</td><td>+20</td></tr>
<tr><td>10h</td><td>+ Yoda1</td><td>5</td><td>126.8335386</td><td>96.8335386</td><td>+30</td></tr>
<tr><td>10h</td><td>+ Yoda1</td><td>11</td><td>51.789125</td><td>61.789125</td><td>-10</td></tr>
</table>

## Supporting observations

Numbered as in `python checks.py`.

1. The Mean and SD rows of both sheets equal AVERAGE/STDEV of all 30 rows of each column (for example `WT -` 121.778, SD 19.507). Over rows 1-15 alone the means would be different (WT -: 121.509; `+ Yoda1`: 80.972 against a published 74.209).
2. The 13 altered cells are 7 raised and 6 lowered; the offsets are -40, -30, -20, -20, -10, -10, +10, +20, +20, +20, +30, +30, +60. None occurs in `WT -`, `TLR4 KO -` or `DMSO`.
3. Whole-number cells: none among the 105 cells of rows 1-15, one among rows 16-30 (`+ Yoda1`, cell 19: 55). The two halves of a column differ in mean and SD, for example `DMSO` mean 117.84 (rows 1-15) and 129.76 (rows 16-30).
4. Recomputed from the sheets, the Dunnett comparison of panel 10h gives p = 0.1056 for `+ GsMTx4` against `DMSO`, as published; with only rows 1-15 it would be 0.975. For panel 7d the Tukey comparisons give 0.8873 and 0.1276 where the figure prints p=0.8729 and p=0.1036 (the exact post-hoc settings are not stated).
5. With the 13 altered cells set back to their generated values, the panel 10h `+ GsMTx4` comparison would give p = 0.043 instead of 0.1056, and the panel 7d KO- against KO+ comparison 0.28 instead of 0.1036.

## Not explained

- Rows 16-30 of all seven columns (105 cells). `rngdetect` found no generator among 26,489 indexed streams for them (`screen/`), and `scan_workbook.py` found no other column in the workbook on the same stream. They may come from another source, a different generator or heavier editing.
- Why 13 cells are shifted by multiples of 10, and the three unused stream blocks of 15 draws.
- Two of the p-values of panel 7d (0.8729 and 0.1036) are close to, not equal to, our Tukey recomputation.

## Open checks

- Whether the dots in the printed Supplementary Fig. 7d and 10h are the 30 values of each column (the printed bars sit near 122, 76, 125 and 115 in 7d and 124, 74 and 113 in 10h, matching the sheets' means; the dots were not counted or digitised).
- The raw micrographs and the Fiji measurements behind the areas are not available to us.
- An earlier version (thesis or preprint by the first or senior author) was searched for and not found.
- Other sheets of the workbook were screened with the same generator and found no match, but other generators or seeds outside the index were not tried.

## Technical notes

- NumPy's legacy `RandomState` draws normals by the polar method from pairs of uniform draws. "Position" counts standard-normal draws. The stream here is the one that starts after an odd number of uniform draws (the screen's `numpy_legacy:normal:odd`); `rs.random_sample(1)` before `standard_normal` reproduces it. An odd number of uniform draws before the normals (for instance one `np.random.random()` call) gives the same stream.
- `np.random.normal(loc, scale, n)` returns `loc + scale * z`; consecutive calls continue one stream, so consecutive columns of 15 sit 15 draws apart.
- A cell counts as reproduced when the published and generated values differ by at most 5e-8 (half of the 7th decimal). `compare.csv` holds the exact generated doubles and `diff = published - generated`.
- The screen flagged four columns (54 cells); this review found the other three columns and the 38 further cells with a test that tolerates cells moved by whole numbers (`scan_workbook.py`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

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
| F1B1 | 41467_2025_57453_MOESM4_ESM.xlsx [Supp Figure 10], column 'DMSO' | `np.random.seed(0)`, then `np.random.random_sample()`, then `np.random.normal(115, 15, 130)` | — | 115–129 | 15 of 15 |
| F1B2 | 41467_2025_57453_MOESM4_ESM.xlsx [Supp Figure 10], column '+ Yoda1' | `np.random.seed(0)`, then `np.random.random_sample()`, then `np.random.normal(78, 10, 155)` | — | 145–154 | 9 of 9 |
| F2B1 | 41467_2025_57453_MOESM4_ESM.xlsx [Supp Figure 7], column 'WT' | `np.random.seed(0)`, then `np.random.random_sample()`, then `np.random.normal(120, 20, 25)` | — | 10–24 | 15 of 15 |
| F2B2 | 41467_2025_57453_MOESM4_ESM.xlsx [Supp Figure 7], column 'TLR4 KO' | `np.random.seed(0)`, then `np.random.random_sample()`, then `np.random.normal(124, 15, 70)` | — | 55–69 | 15 of 15 |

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
| `suppl_fig7d.csv`, `suppl_fig10h.csv` | the two Source Data sheets, transcribed (all 30 rows, the paper's column names) |
| `suppl_summary_rows.csv` | the sheets' Mean and SD cells: formulas and cached values |
| `replay.py` | regenerates rows 1-15 of seven columns with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for the 105 cells of rows 1-15 |
| `checks.py` | summary rows, the 13 altered cells, rows 1-15 vs 16-30, p-values recomputed (needs scipy) |
| `scan_workbook.py`, `screen/` | search of every other column of the workbook; `rngdetect screen` output for rows 16-30 |
| `requirements.txt`, `.gitignore` | dependencies; `sources/` (downloaded workbook and Supplementary Information, not committed) is ignored |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by the Canadian Institutes of Health Research (FDN#154329 to JHB, FDN#143202 to SG and FDN#408445 to AMM), the Natural Sciences and Engineering Research Council (RGPIN#04330 to JHB), the Leona M. and Harry B. Helmsley Charitable Trust to AMM, and the National Institutes of Health Research (NIDDK RC2DK122532 and NIDDK RC2DK118640 to AMM). […] Infrastructure for the Brumell Laboratory was provided by a John Evans Leadership Fund grant from the Canadian Foundation for Innovation and the Ontario Innovation Trust."
