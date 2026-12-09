# Moesgaard et al. (2026) — Individual-Participant 8-Week Resistance Hypertrophy, Fiber CSA & 1RM Dataset (`n = 24`)

* **Authors:** Moesgaard L, Moreno-Justicia R, Schmalbruch J, Jessen S, Stocks B, Andersen NR, Nielsen JJ, Yonamine CY, Treebak JT, Bangsbo J, Prats C, Sylow L, Deshmukh AS, Hostrup M
* **Year:** 2026
* **Journal:** *Nature Communications*, 17, 1812
* **DOI:** [10.1038/s41467-026-77275-9](https://doi.org/10.1038/s41467-026-77275-9) (PMID: `42823422`, PMCID: `PMC13631314`)

## Verbatim Abstract

> Skeletal muscle hypertrophy is a hallmark of resistance training that improves health and longevity. However, despite physiological differences between sexes and fiber types, the underlying proteome changes with resistance training have not been studied in a sex- and fiber type-specific manner. Herein, we show sex- and fiber type-specific remodeling of the human skeletal muscle proteome following 8 weeks of resistance training. Type II fibers exhibited much greater adaptations across both sexes, whereas the main sex difference was a greater remodeling of intermediate filaments in females. Of particular interest, cysteine and glycine-rich protein 3 (CSRP3, also known as muscle LIM protein) was upregulated across sex and fiber types, and correlated with hypertrophy. Follow-up experiments in mice using adeno-associated virus-mediated overexpression of Csrp3 demonstrated that CSRP3 promotes muscle hypertrophy and activates key hypertrophic and proteolytic pathways. Collectively, this study provides a comprehensive resource of the sex- and fiber type-specific proteomic adaptations to resistance training and identifies CSRP3 as a regulator of skeletal muscle mass.

## Why This Paper Is Here: Complete Per-Participant Pre/Post Data for All 24 Subjects (`12 M, 12 F`)

Moesgaard et al. (2026) publishes the complete per-participant `Source Data` (`41467_2026_77275_MOESM12_ESM.xlsx`, Sheets `Figure 1B-C`, `Supplementary fig 1`, and `Supplementary fig 2`) for all **24 human participants** (`id = 2..31`) before and after 8 weeks ($3\times/\text{wk}$) of supervised knee-extensor resistance training (`leg press` + `leg extension`, 3 sets of 8–12 RM to failure):

* **Baseline Anthropometry & Cardiorespiratory Fitness (`Supplementary fig 2`):**
  * Exact `sex`, `kg` (body mass), `lbm` (whole-body lean mass), `vo2max (mL/min)`, `vo2max_kg (mL/kg/min)`, and `vo2max_lbm (mL/kg LBM/min)` for every participant.
* **Single-Fiber Type I (`MHC-I`) vs. Type II (`MHC-II`) Cross-Sectional Area & Fiber Distribution (`Supplementary fig 1`):**
  * Exact Pre and Post `csa_mhc1` ($\mu\text{m}^2$, `Slow` pool CSA), `csa_mhc2` ($\mu\text{m}^2$, `Fast` pool CSA), and `dist_ihc_mhc1` (immunohistochemical Type I `alpha_slow` fraction) for every participant.
  * Across the 23 participants with complete paired IHC biopsies, **Type II (`Fast`) fiber CSA increased by $+24.5 \pm 5.2\%$** (mean fold `1.245x`, from $4639 \to 5669\;\mu\text{m}^2$), significantly exceeding **Type I (`Slow`) fiber CSA hypertrophy ($+14.8 \pm 4.3\%$**, mean fold `1.148x`, from $4423 \to 4952\;\mu\text{m}^2$).
* **Leg Lean Body Mass & 1RM Leg Press Strength (`Figure 1B-C`):**
  * Exact Pre and Post `lbm_legs (kg)` and `lp_1rm (kg)` for all 24 participants.

### Individual-Level Initialization & Simulation in `test_paper.py`
In `test_paper.py`, all **24 individuals** are initialized with their own baseline `alpha_slow` (`dist_ihc_mhc1`), baseline Type I & Type II fiber CSAs (`csa_mhc1_pre`, `csa_mhc2_pre`), and baseline $\dot{V}\text{O}_{2\max}$ (`vo2max_kg`), and simulated through the 8-week resistance training protocol in `models/adaptation.ant`.
