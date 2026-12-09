# Granata et al. (2016) — Normal-Volume, High-Volume Twice-Daily & Reduced-Volume Taper Mitochondrial Dynamics

* **Authors:** Granata C, Oliveira RSF, Little JP, Renner K, Bishop DJ
* **Year:** 2016
* **Journal:** *The FASEB Journal*, 30(10), 3413–3423
* **DOI:** [10.1096/fj.201500100r](https://doi.org/10.1096/fj.201500100r) (PMID: `27402675`)

## Verbatim Abstract

> Increased mitochondrial content and respiration have both been reported after exercise training. However, no study has directly compared how different training volumes influence mitochondrial respiration and markers of mitochondrial biogenesis. Ten healthy men performed high-intensity interval cycling during 3 consecutive training phases; 4 wk of normal-volume training (NVT; 3/wk), followed by 20 d of high-volume training (HVT; 2/d) and 2 wk of reduced-volume training (RVT; 5 sessions). Resting biopsy samples (vastus lateralis) were obtained at baseline and after each phase. No mitochondrial parameter changed after NVT. After HVT, mitochondrial respiration and citrate synthase activity (∼40-50%), as well as the protein content of electron transport system (ETS) subunits (∼10-40%), and that of peroxisome proliferator-activated receptor γ coactivator-1α (PGC-1α), NRF1, mitochondrial transcription factor A (TFAM), PHF20, and p53 (∼65-170%) all increased compared to baseline; mitochondrial specific respiration remained unchanged. After RVT, all the mitochondrial parameters measured except citrate synthase activity (∼36% above initial) were not significantly different compared to baseline (all P > 0.05). Our findings demonstrate that training volume is an important determinant of training-induced mitochondrial adaptations and highlight the rapid reversibility of human skeletal muscle to a reduction in training volume.-Granata, C., Oliveira, R. S. F., Little, J. P., Renner, K., Bishop, D. J. Mitochondrial adaptations to high-volume exercise training are rapidly reversed after a reduction in training volume in human skeletal muscle.

## Why This Paper Is Here: Multi-Phase Volume Overload & Rapid Taper Reversal

Granata et al. (2016) tracked *vastus lateralis* biopsies across **three consecutive training phases** in active men (`recreationally_active` cohort):
1. **Phase 1 — Normal-Volume Training (`NVT`, 4 weeks, 3 sessions/wk):** Modest/non-significant mitochondrial shift because 3 sessions/wk is close to the habitual maintenance load of already-active men.
2. **Phase 2 — High-Volume Training (`HVT`, 20 days, twice-daily = 12 sessions/wk):** Massive volume overload drives mitochondrial respiration and citrate synthase up to **$\sim +40\text{–}50\%$ above baseline** ($1.40\times$), while **mitochondrial-specific respiration per unit mitochondrion remains unchanged**.
3. **Phase 3 — Reduced-Volume Training / Taper (`RVT`, 2 weeks, 5 sessions total):** Stepping volume back down causes a rapid partial reversal of the HVT mitochondrial surge within just 14 days (returning toward $+20\text{–}36\%$ above initial baseline).

## ⚠️ Methodological Quality & Reliability Warning (`study_quality: low`)

**If future model refinements violate the quantitative bounds of this paper, do not contort the model to fit it.** Upon full-text inspection of `fj.201500100r.pdf`, this study has severe statistical and reporting flaws:
1. **No multiple-testing correction across 31 outcomes:** The authors ran 31 separate one-way repeated-measures ANOVAs across Table 1, Table 2, and Figures 2–6 with zero family-wise or FDR correction (claiming significance on borderline p-values such as $P = 0.040$ and $P = 0.049$).
2. **Huge inter-individual noise & zero individual data reported:** Despite $n = 10$ (reused from a subgroup of an earlier study), no individual subject trajectories are reported, and standard deviations are nearly as large as the claimed effects (e.g., CS activity after HVT increased by $+49.9 \pm 49.0\%$, and after RVT remained $+36.2 \pm 47.0\%$; body mass was $80 \pm 14\;\text{kg}$ with $\dot{V}\text{O}_{2\text{Peak}}$ at $45.1 \pm 7.6\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$).
3. **No control group:** All 10 subjects went through NVT $\to$ HVT $\to$ RVT sequentially without a parallel control arm.
