# Moesgaard et al. (2026) — Individual-Participant 8-Week Resistance Hypertrophy, Fiber CSA & 1RM Dataset (`n = 24`)

* **Authors:** Moesgaard L, Moreno-Justicia R, Schmalbruch J, Jessen S, Stocks B, Andersen NR, Nielsen JJ, Yonamine CY, Treebak JT, Bangsbo J, Prats C, Sylow L, Deshmukh AS, Hostrup M
* **Year:** 2026
* **Journal:** *Nature Communications*, 17, 10445
* **DOI:** [10.1038/s41467-026-77275-9](https://doi.org/10.1038/s41467-026-77275-9) (PMID: `42823422`, PMCID: `PMC13631314`)

## Verbatim Abstract

> Skeletal muscle hypertrophy is a hallmark of resistance training that improves health and longevity. However, despite physiological differences between sexes and fiber types, the underlying proteome changes with resistance training have not been studied in a sex- and fiber type-specific manner. Herein, we show sex- and fiber type-specific remodeling of the human skeletal muscle proteome following 8 weeks of resistance training. Type II fibers exhibited much greater adaptations across both sexes, whereas the main sex difference was a greater remodeling of intermediate filaments in females. Of proteins that were specifically upregulated in type II fibers, overexpression of CSRP3 increased muscle mass in mice, indicating a role of fiber type-specific upregulation of CSRP3 in muscle hypertrophy. In addition, abundance of proteins involved in translation correlated with fiber hypertrophy and differed between sexes and fiber types. These findings demonstrate sex- and fiber type differences in muscle physiology and their contributions to resistance training-induced adaptions and implicate involvement of CSRP3 in resistance training-induced muscle hypertrophy.

## Verified Full-Text Methods & Study Design

* **Cohort (`n = 24`):** 12 males (`28 ± 7` years, mean ± SD) and 12 females (`27 ± 7` years), aged 18–45 years, BMI < 27, non-smokers without chronic disease or prescription medication, and performing resistance training $\le 1\times/\text{wk}$ in the preceding 12 months (University of Copenhagen; Ethics `H-18007889`; ClinicalTrials.gov `NCT04136457`).
* **Resistance Training Protocol:** 8 weeks of supervised lower-body resistance training performed $3\times/\text{wk}$ on non-consecutive days (`24` sessions). Each session comprised **leg press** and **leg extension**, with **3 sets of 8–12 repetitions to momentary muscular failure** per exercise (6 hard sets/session, 18 sets/wk) and 2 min rest between sets.
* **Assessments (Pre and 3 days Post):**
  * **Body composition:** Two consecutive Lunar iDXA scans after 10 min supine rest (euhydrated).
  * **Strength (1RM leg press):** Warm-up of 6, 4, and 2 reps at 50%, 70%, and 80% anticipated 1RM, followed by single-repetition attempts (3 min rest) to maximum load within 5 attempts.
  * **Baseline $\dot{V}\text{O}_{2\max}$:** Breath-by-breath (Oxycon Pro) ramp test on a Monark LC7 bike ergometer (starting at 100 W, $+1\;\text{W}/2\;\text{s}$ at ~90 rpm until cadence $<70\;\text{rpm}$).
  * **Muscle biopsies:** *m. vastus lateralis* Bergström needle biopsy with suction (4 mm) before and 3 days after the last training bout. Single fibers (40/biopsy) were dissected after freeze-drying and typed via MYH7 (type I) and MYH2 (type II) dot blotting for timsTOF DIA-PASEF proteomics (`3197` proteins detected, `2883` quantified in $\ge 70\%$ of samples in at least one group; 1 female excluded from proteomics due to low protein abundance, leaving `n = 12 M, 11 F`; 1 female, ID 8, lacked pre-training IHC CSA, leaving `n = 23` paired IHC biopsies).

## Verified Results & Per-Participant Source Data (`n = 24`)

Complete per-participant `Source Data` (`41467_2026_77275_MOESM12_ESM.xlsx`, Sheets `Figure 1B-C`, `Supplementary fig 1`, and `Supplementary fig 2`) are encoded in `numbers.yaml` for all **24 human participants** (`id = 2..31`):

* **Leg Lean Body Mass (`Figure 1B`, `n = 24`):** Increased significantly in both sexes (`p = 0.0004` females, `p = 0.0002` males; sex difference `p = 0.813`):
  * Overall (`n = 24`): Pre `17.70 ± 3.42 kg` $\to$ Post `18.25 ± 3.49 kg`, $\Delta = +0.55 \pm 0.44\;\text{kg}$ (mean individual fold `1.0321 ± 0.0256 SD`).
  * Females (`n = 12`): Pre `14.80 ± 1.20 kg`, $\Delta = +0.53 \pm 0.37\;\text{kg}$; Males (`n = 12`): Pre `20.60 ± 2.17 kg`, $\Delta = +0.57 \pm 0.51\;\text{kg}$.
* **1RM Leg Press (`Figure 1C`, `n = 24`):** Increased significantly in both sexes (`p = 4.413e-8` females, `p = 7.613e-10` males; sex difference `p = 0.203`):
  * Overall (`n = 24`): Pre `156.25 ± 60.24 kg` $\to$ Post `236.04 ± 69.25 kg`, $\Delta = +79.8 \pm 33.0\;\text{kg}$ (mean individual fold `1.5708 ± 0.2764 SD`).
  * Females (`n = 12`): Pre `118.33 ± 25.50 kg`, $\Delta = +71.5 \pm 31.2\;\text{kg}$; Males (`n = 12`): Pre `194.17 ± 61.64 kg`, $\Delta = +88.1 \pm 33.9\;\text{kg}$.
* **Single-Fiber Type I (`MHC-I`) vs. Type II (`MHC-II`) Cross-Sectional Area (`Supplementary fig 1`, `n = 23` paired biopsies):**
  * **Type I (`MHC-I` / Slow) CSA:** Pre `4406.3 ± 886.7` $\to$ Post `5060.7 ± 947.4` $\mu\text{m}^2$; mean per-individual fold change **`1.1703 ± 0.2325` SD** (`+17.0%`, 95% population spread `[0.7145, 1.6261]`).
  * **Type II (`MHC-II` / Fast) CSA:** Pre `4433.2 ± 1495.1` $\to$ Post `5656.1 ± 1630.0` $\mu\text{m}^2$; mean per-individual fold change **`1.3101 ± 0.2813` SD** (`+31.0%`, 95% population spread `[0.7587, 1.8615]`).
  * Baseline IHC Type I area proportion (`dist_ihc_mhc1`, `n = 24`): `0.536 ± 0.169` overall (`0.512 ± 0.193` M, `0.561 ± 0.144` F; `p = 0.112` between sexes, unchanged post-training `p = 0.739`).
* **Baseline $\dot{V}\text{O}_{2\max}$ (`Supplementary fig 2`, `n = 24`):** `45.04 ± 5.15 mL/kg/min` overall (`47.94 ± 3.26` M, `42.14 ± 5.14` F); higher in males per kg body mass but not per kg LBM.
* **Proteomics & Mechanistic Findings:** Resistance training regulated 313 upregulated and 139 downregulated proteins (main effect, FDR < 0.05), predominantly in type II fibers (164 regulated in female type II, 101 in male type II vs. 9 and 7 in female/male type I). Baseline translational machinery abundance correlated with fiber CSA hypertrophy (`r = 0.341, p = 0.023`). Type II-specific upregulation of CSRP3 was validated in mice via rAAV9 overexpression (+4% gastrocnemius, +6% tibialis anterior mass after 4 weeks).

### Individual-Level Initialization & Simulation in `test_paper.py`
In `test_paper.py`, all **24 individuals** (`23` with paired IHC fiber CSA) are initialized with their own baseline `alpha_slow` (`dist_ihc_mhc1`), baseline Type I & Type II fiber CSAs (`csa_mhc1_pre`, `csa_mhc2_pre`), baseline specific strength (`lp_1rm_pre / lbm_legs_pre`), and baseline $\dot{V}\text{O}_{2\max}$ (`vo2max_kg`), and simulated through the 8-week resistance training protocol in `wob_physio`.
