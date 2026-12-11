# Seaborne et al. (2018) — Individual-Participant 21-Week Resistance Training, Detraining & Retraining Dataset (`n = 8`)

* **Authors:** Seaborne RA, Strauss J, Cocks M, Shepherd S, O'Brien TD, van Someren KA, Bell PG, Murgatroyd C, Morton JP, Stewart CE, Sharples AP
* **Year:** 2018
* **Journal:** *Scientific Data*, 5, 180213
* **DOI:** [10.1038/sdata.2018.213](https://doi.org/10.1038/sdata.2018.213) (PMID: `30375987`, PMCID: `PMC6207066`)

## Verbatim Abstract

> Skeletal muscle tissue demonstrates an extensive plasticity, responding dynamically to sustained mechanical loading and unloading with muscle hypertrophy and atrophy respectively. Furthermore, mammalian skeletal muscle has been suggested to retain an epigenetic memory of earlier acute and chronic anabolic stimuli when encountering later muscle hypertrophy. Here we provide the raw and processed methylome dataset (over 850,000 CpG sites) analysed from human vastus lateralis skeletal muscle needle biopsies obtained from eight healthy male participants at baseline, after an acute bout of resistance exercise, and following 7 weeks of resistance exercise training (loading), 7 weeks of exercise cessation (unloading) and a subsequent period of 7 weeks resistance exercise retraining (reloading). Alongside this deep methylome dataset, we provide complete per-participant morphological and functional validation data (lower-limb lean mass via DEXA and quadriceps isometric voluntary contraction torque) across all experimental phases.

## Why This Paper Is Here: Complete Per-Participant 4-Timepoint Loading $\to$ Unloading $\to$ Reloading Trajectories

Table 2 of Seaborne et al. (2018) reports the exact numbers for every single participant (`Participant 1` to `Participant 8`) across all 4 phases (`Baseline` $\to$ `7-wk Training` $\to$ `7-wk Detraining` $\to$ `7-wk Retraining`):

| Participant | Age | Height (cm) | Mass (kg) | Lower-Limb Lean Mass ($\text{kg}$): Base $\to$ Train $\to$ Detrain $\to$ Retrain | Quadriceps Isometric Torque ($\text{N}\cdot\text{m}$): Base $\to$ Train $\to$ Detrain $\to$ Retrain |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Participant 1`** | 39 | 175.0 | 72.8 | $17.21 \to 18.77 \to 17.62 \to 19.55$ | $223.4 \to 245.2 \to 217.6 \to 257.6$ |
| **`Participant 2`** | 19 | 182.2 | 72.2 | $20.28 \to 22.50 \to 21.20 \to 23.91$ | $336.9 \to 352.6 \to 327.3 \to 399.1$ |
| **`Participant 3`** | 29 | 177.2 | 78.6 | $20.00 \to 21.00 \to 19.88 \to 21.81$ | $274.2 \to 344.1 \to 319.2 \to 370.3$ |
| **`Participant 4`** | 27 | 196.0 | 117.8 | $24.14 \to 25.60 \to 24.48 \to 26.00$ | $390.0 \to 439.3 \to 364.3 \to 452.6$ |
| **`Participant 5`** | 32 | 176.4 | 79.0 | $19.54 \to 20.77 \to 20.31 \to 21.95$ | $304.6 \to 345.9 \to 349.2 \to 380.5$ |
| **`Participant 6`** | 30 | 174.4 | 74.0 | $19.52 \to 20.48 \to 19.93 \to 22.31$ | $310.6 \to 320.2 \to 315.7 \to 332.5$ |
| **`Participant 7`** | 23 | 172.0 | 68.0 | $15.58 \to 16.12 \to 15.47 \to 17.43$ | $233.3 \to 224.2 \to 219.8 \to 254.4$ |
| **`Participant 8`** | 32 | 171.5 | 97.8 | $16.94 \to 18.64 \to 17.52 \to \text{—}$ | $244.7 \to 224.5 \to 198.8 \to \text{—}$ |

### Individual-Level Initialization & Simulation in `test_paper.py`
In `test_paper.py`, each of the 8 participants is initialized with their own baseline lower-limb lean mass (`A_CSA_basal`) and simulated across the 3 consecutive 7-week phases (`7-wk Training` $\to$ `7-wk Detraining` $\to$ `7-wk Retraining`) defined locally in `numbers.yaml`.

## Full-Text Audit Note (PDF Mismatch & Recomputed Paired Statistics)

- **Bundled PDF Mismatch:** The PDF currently stored in this folder (`41598_2019_Article_40787.pdf`) is **not** Seaborne et al. (2018, *Scientific Data* 5:180213, DOI `10.1038/sdata.2018.213`). It is a follow-up bioinformatics study by **Turner DC, Seaborne RA & Sharples AP (2019)**, *"Comparative Transcriptome and Methylome Analysis in Human Skeletal Muscle Anabolism, Hypertrophy and Epigenetic Memory"*, *Scientific Reports* 9:4251 (`10.1038/s41598-019-40787-0`), which pools public acute (110 arrays) and chronic (181 arrays) resistance-exercise transcriptomes against the Seaborne et al. (2018) methylome (citing Seaborne et al. 2018 *Sci Rep* 8:1898 as Ref. 12 and *Sci Data* 5:180213 as Ref. 20). Consequently, Table 2 and the 3-phase training protocol parameters could not be re-verified from the bundled PDF; the previously human-verified Table 2 values are preserved pending replacement of the PDF with `sdata.2018.213`.
- **Recomputed Paired Summary Statistics (from Table 2 individual trajectories):**
  - Baseline LBM (`n = 8`): $19.15 \pm 2.63\text{ kg}$; Baseline Quadriceps IVC (`n = 8`): $289.7 \pm 57.1\text{ N}\cdot\text{m}$.
  - 7-wk Loading LBM fold (`n = 8`): $1.070 \pm 0.027$ SD ($\text{SE} = 0.010$, 95% paired CI $[1.051, 1.089]$).
  - 7-wk Unloading/Detraining LBM fold (`n = 8`): $1.021 \pm 0.020$ SD ($\text{SE} = 0.007$, 95% paired CI $[1.007, 1.034]$).
  - 7-wk Reloading/Retraining LBM fold (`n = 7`): $1.124 \pm 0.034$ SD ($\text{SE} = 0.013$, 95% paired CI $[1.099, 1.149]$).
  - Quadriceps IVC fold changes: Loading $1.071 \pm 0.107$ (`n = 8`), Unloading $0.995 \pm 0.115$ (`n = 8`), Reloading $1.180 \pm 0.096$ (`n = 7`).
- **Model Discrepancy:** Replacing the previously padded SEs/CIs with exact unpadded paired 95% CIs exposes an open model discrepancy (`model_discrepancy.status: open`): the current adaptation model over-predicts leg mass retention during 7-wk unloading ($1.076\times$ vs. $1.021\times$; Detrain PIT KS $p < 0.001$) and slightly over-predicts loading ($1.092\times$ vs. $1.070\times$) and reloading ($1.162\times$ vs. $1.124\times$).
