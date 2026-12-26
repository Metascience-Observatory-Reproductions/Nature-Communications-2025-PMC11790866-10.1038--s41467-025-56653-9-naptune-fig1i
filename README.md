# Reproducing data in "NAPTUNE: nucleic acids and protein biomarkers testing via ultra-sensitive nucleases escalation" with a random number generator

**Summary**

- The source data of **Figure 1i** (sheet "Figure 1" of `41467_2025_56653_MOESM7_ESM.xlsx`: three conditions × three replicates × 75 minutes) equal, in **659 of 675 cells**, the output of one NumPy program seeded once with `np.random.seed(0)`.
- Each replicate column is a logistic curve plus a multiple of standard-normal draws: `8/(1+exp(-0.1(t-35))) + 0.5 + 0.5·z` for the rising curve, `2/(1+exp(-0.03(t-35))) + 0.2·z` and `1/(1+exp(-0.01(t-35))) + 0.1·z` for the two flat curves.
- The three "replicates" of each condition share one curve exactly and differ only in which 75 draws they take; the draws come from one 15 × 75 block, in order.
- All 450 cells of the two flat curves are reproduced. In the rising curve, 209 of 225 cells are reproduced; 14 of the other 16 differ from the program by a round amount (±0.1 to 1.0).
- The paper presents the panel as real-time fluorescence measurements "conducted in triplicate"; it does not mention simulation.

## Paper

Tao Hu, Xinxin Ke, Yingying Yu, Hongmei Feng, Senfeng Zhang, Yinuo Cui, Boyang Zhang, Min He, Yinbing Tang, Lei Liu, Yu Lin, Quanquan Ji, Chuanxia Chen, Chunlong Xu, Chunyi Hu. "NAPTUNE: nucleic acids and protein biomarkers testing via ultra-sensitive nucleases escalation". *Nature Communications* 16, article 1331 (2025).
DOI: [10.1038/s41467-025-56653-9](https://doi.org/10.1038/s41467-025-56653-9) · Europe PMC: [PMC11790866](https://europepmc.org/article/PMC/PMC11790866)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The source-data workbook `41467_2025_56653_MOESM7_ESM.xlsx` has 13 sheets. Sheet "Figure 1" holds, under the heading "Figure 1i", a time column (P, 0–74 min) and nine columns headed Replicate1–3 three times (Q–S, T–V, W–Y), rows 6–80, values with 6 decimals. The sheet does not name the conditions. Q–S rise from about 0.5 to 8.5 (the curve with cleavage); T–V and W–Y stay below about 1.6 (the curves with minimal activity). `figure1i_source_data.csv` is the transcription (`sheet_row` = spreadsheet row).

What the paper says about these data:

- Figure 1i legend: "Real-time profiles of signal response using fluorophore-quencher labeled P2 enable monitoring of the cleavage of P2 by Pf Ago-gDNA. All the experiments were conducted in triplicate and graphs were represented by mean (bold line) ± standard deviation (SD)."
- Results: "Real-time tracking of this process using fluorophore-quencher (FQ) labeled P2 confirmed that cleavage action was evident when APE1, P1, target RNA, and Pf Ago were present, whereas minimal activity was observed upon the introduction of ALP (Fig. 1h, i )."
- Statistics: "We used GraphPad Prism version 9.5 (GraphPad Software Inc.) for statistical analysis."
- Data availability: "All data generated or analyzed during this study are included in this article and its Supplementary Information file. Source data are provided with this paper."

## Finding

```python
import numpy as np

t = np.arange(75)                                   # minutes 0-74
np.random.seed(0)                                   # seeded once
z = np.random.normal(0, 1, (15, 75))                # 15 blocks of 75 draws

def logistic(top, k):
    return top / (1 + np.exp(-k * (t - 35)))

rising = [logistic(8, 0.1) + 0.5 + 0.5 * z[3], logistic(8, 0.1) + 0.5 + 0.5 * z[4],
          logistic(8, 0.1) + 0.52 + 0.5 * z[5]]                        # columns Q, R, S
flat_2 = [logistic(2, 0.03) + 0.2 * z[k] for k in (6, 7, 8)]           # columns T, U, V
flat_1 = [logistic(1, 0.01) + 0.1 * z[k] for k in (12, 13, 14)]        # columns W, X, Y

for name, block in [("Q-S", rising), ("T-V", flat_2), ("W-Y", flat_1)]:
    for column in block:
        print(name, np.round(column, 6).tolist())
```

- **Curves.** All three conditions use the same logistic form centred at minute 35, with heights 8, 2 and 1 and rates 0.1, 0.03 and 0.01. The rising curve has a baseline of 0.5 (0.52 for its third replicate); the others have none.
- **Noise.** The scales 0.5, 0.2 and 0.1 are exact (the fitted values are 0.5000, 0.2000 and 0.1000 to four or more digits). Each replicate takes its own row of the 15 × 75 draw block: rows 3–5, 6–8 and 12–14. Rows 0–2 and 9–11 are not used in this panel.
- **Rounding.** Every reproduced cell equals the generated value rounded to 6 decimals.
- The paper does not say the curves were simulated or generated by a program.

Run `python replay.py`. It writes `compare.csv` and ends with `659 of 675 published cells reproduced exactly (9 columns x 75 rows); 16 target-trace cells differ as listed in EDITED`. It exits 1 if any other cell differs.

## Published vs generated values

First and last two minutes of one replicate per condition; all 675 cells are in `compare.csv`.

| minute | Q published | Q generated | T published | T generated | W published | W generated |
|---|---|---|---|---|---|---|
| 0 | 0.766129 | 0.766129 | 0.307525 | 0.307525 | 0.267209 | 0.267209 |
| 1 | 0.836617 | 0.836617 | 0.694104 | 0.694104 | 0.347466 | 0.347466 |
| 72 | 8.598461 | 8.598461 | 1.168015 | 1.168015 | 0.614017 | 0.614017 |
| 73 | 8.625225 | 8.125225 | 1.337565 | 1.337565 | 0.732788 | 0.732788 |
| 74 | 8.826305 | 8.526305 | 1.574714 | 1.574714 | 0.797689 | 0.797689 |

## Not explained

The 16 cells of the rising curve that the program does not give (published − generated):

| column | minute: difference |
|---|---|
| Q | 10: −0.4, 11: −0.4, 12: +0.8, 73: +0.5, 74: +0.3 |
| R | 0: +0.2, 72: +0.2, 73: +0.7, 74: −0.1 |
| S | 2: +0.7, 5: +0.2, 7: +0.498379, 10: +0.4, 11: +0.2, 13: −1.0, 74: −0.311853 |

Fourteen are the generated value plus or minus a round number, to all six decimals. How the other two (S at minutes 7 and 74) were obtained is not known.

## Open checks

- The plotted panel (mean ± SD of each condition) was not compared point by point with the sheet.
- The other 12 sheets and the other panels of sheet "Figure 1" were searched for further seed-0 blocks (offsets below 20,000, cubic trends) with none found; other generators and seeds, and recipes other than trend plus noise, were not searched beyond the `rngdetect` screen.
- Which condition each block belongs to (target, +ALP, non-target) is inferred from the curves' levels, not stated in the sheet.

## Status

- Found with `rngdetect` version 0.1.0 (trend-plus-noise pass over PMC Open Access supplementary spreadsheets, 2026-12-11). The pass found the three W–Y columns; the logistic form and the other six columns were worked out by hand.
- Reviewer verdict: *pending*.
- The authors were emailed on 17 December 2026. The journal has not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy only), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

## Technical notes

- The stream is NumPy's legacy `RandomState` (MT19937) with the polar normal method; `np.random.normal(0, 1, (15, 75))` gives the same 1,125 values as 15 consecutive calls of 75 draws.
- Stream positions (standard normals after seeding): Q–S 225–449, T–V 450–674, W–Y 900–1,124.
- `compare.csv`: `_generated` is the unrounded value, `_diff` is published − generated.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_56653_MOESM7_ESM.xlsx [Figure 1], column 'Replicate1' | `numpy_legacy:normal:even`, seed 0: not replayed by the kit (trend match: the kit replays only ordered affine blocks) | — | 900–974 | — of 75 |
| F1B2 | 41467_2025_56653_MOESM7_ESM.xlsx [Figure 1], column 'Replicate2' | `numpy_legacy:normal:even`, seed 0: not replayed by the kit (trend match: the kit replays only ordered affine blocks) | — | 975–1049 | — of 75 |
| F1B3 | 41467_2025_56653_MOESM7_ESM.xlsx [Figure 1], column 'Replicate3' | `numpy_legacy:normal:even`, seed 0: not replayed by the kit (trend match: the kit replays only ordered affine blocks) | — | 1050–1124 | — of 75 |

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
| `figure1i_source_data.csv` | transcription of `41467_2025_56653_MOESM7_ESM.xlsx` [Figure 1], P6:Y80, plus `sheet_row` |
| `replay.py` | regenerates all 675 cells with NumPy only, writes `compare.csv`, exits non-zero on any unexpected mismatch |
| `compare.csv` | published, generated (unrounded) and difference for every cell |
| `requirements.txt` | `numpy` |
| `sources/` | the source-data workbook, kept locally (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit for the three screen-matched columns (W–Y); it does not replay trend matches, `replay.py` above does |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "We would like to express our appreciation to the Natural Science Foundation of Zhejiang Province of China (Grant Nos. LQ23H200005 and LTGC24H200001) and the National Natural Science Foundation of China (Grant No. 22304157) for their generous support, which contributed significantly to the research presented herein. Additionally, we acknowledge the Presidential Young Professorship (PYP) start-up funding (Grant No. 23-0178-0002), Singapore MOE Tier 1 (23-0443-A0001) and National Centre for Infectious Diseases (NCID) PREPARE funding (24-0994-P0001) provided by the National University of Singapore, which has played a pivotal role in facilitating our scientific endeavors and advancing our work in this field."
