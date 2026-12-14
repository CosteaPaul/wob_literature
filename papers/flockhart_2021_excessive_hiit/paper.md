# Flockhart et al. (2021) — Excessive HIIT Impairs Intrinsic Mitochondrial Respiration & Glucose Tolerance

* **Authors:** Flockhart M, Nilsson LC, Tais S, Ekblom B, Apró W, Larsen FJ
* **Year:** 2021
* **Journal:** *Cell Metabolism*, 33(5), 957–970.e6
* **DOI:** [10.1016/j.cmet.2021.02.017](https://doi.org/10.1016/j.cmet.2021.02.017) (PMID: `33740420`; ClinicalTrials.gov: `NCT04753021`)
* **Companion Open-Access Analysis (Identical Cohort):** Flockhart M, Nilsson LC, Ekblom B, Larsen FJ (2022), *Sports Medicine - Open*, 8(1):136, DOI: [10.1186/s40798-022-00523-x](https://doi.org/10.1186/s40798-022-00523-x) (`PMC9636365`).

## Verbatim Abstract

> Exercise training positively affects metabolic health through increased mitochondrial oxidative capacity and improved glucose regulation and is the first line of treatment in several metabolic diseases. However, the upper limit of the amount of exercise associated with beneficial therapeutic effects has not been clearly identified. Here, we used a training model with a progressively increasing exercise load during an intervention over 4 weeks. We closely followed changes in glucose tolerance, mitochondrial function and dynamics, physical exercise capacity, and whole-body metabolism. Following the week with the highest exercise load, we found a striking reduction in intrinsic mitochondrial function that coincided with a disturbance in glucose tolerance and insulin secretion. We also assessed continuous blood glucose profiles in world-class endurance athletes and found that they had impaired glucose control compared with a matched control group.

## Experimental Protocol & Cohort (`NCT04753021`)

* **Cohort ($n = 11$ recreationally active healthy adults; 6F, 5M):**
  * Age $27 \pm 6\;\text{yr}$, Mass $69 \pm 11\;\text{kg}$, Height $171 \pm 9\;\text{cm}$.
  * Baseline $\dot{V}\text{O}_{2\max} = 3348 \pm 617\;\text{mL}\cdot\text{min}^{-1}$ ($\sim 48.5\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$), $W_{\max} = 265 \pm 47\;\text{W}$, Lactate Threshold $= 177 \pm 35\;\text{W}$.
  * Exercised regularly ($< 5\;\text{h}\cdot\text{wk}^{-1}$ endurance), no regular HIIT.
* **4-Week Progressive Cycling HIIT Overload (14 supervised sessions at $\sim 90\text{–}95\%\;\dot{V}\text{O}_{2\max}$, $5\times 4'\,/\,3'$ and $5\times 8'\,/\,3'$ intervals):**
  1. **Week 1 — Light Training (`LT`):** $36\;\text{min}\cdot\text{wk}^{-1}$ HIIT.
  2. **Week 2 — Moderate Training (`MT`):** $90\;\text{min}\cdot\text{wk}^{-1}$ HIIT.
  3. **Week 3 — Excessive / Maladaptive Training (`ET` / `MAL`):** $152\;\text{min}\cdot\text{wk}^{-1}$ HIIT (almost daily HIIT).
  4. **Week 4 — Recovery Taper (`RE`):** $53\;\text{min}\cdot\text{wk}^{-1}$ HIIT ($40\%$ volume reduction: $3\times 8'$ and $3\times 4'$).
* **Biopsies & OGTT:** *Vastus lateralis* biopsies collected at baseline (`BL`) and 14 h after the last HIIT session of each phase (`LT`, `MT1`, `MAL`, `RE`) in the fasted state following a standardized recovery drink + evening meal.

## Key Quantitative Findings

1. **Intrinsic Mitochondrial Respiration (IMR, Complex I+II per mitochondrial protein):** Dropped by **$-40\%$** ($\sim 0.60\times$ normal) after Week 3 (`ET`/`MAL`, $152\;\text{min}\cdot\text{wk}^{-1}$ HIIT), then **rebounded back to normal ($\sim 1.0\times$)** after Week 4 (`RE`) taper — while markers of **mitochondrial content** (CS / OXPHOS subunits) remained unchanged or increased.
2. **Performance & $\dot{V}\text{O}_2$:** HIIT power output increased through `LT` $\to$ `MT`, **stalled (plateaued)** during `ET`/`MAL`, and peaked after `RE`; $\dot{V}\text{O}_2$ during HIIT continued rising while submaximal cycling economy worsened.
3. **Systemic Maladaptation Markers (11/11 subjects during `MAL`; 0/11 during `BL`, `LT`, `MT1`, `RE`):**
   * Peak HIIT $\text{HR}_{\max}$: $183.6 \to 178.5\;\text{bpm}$ ($-5.1\;\text{bpm}$).
   * End-HIIT blood lactate: $13.28 \to 12.03\;\text{mmol}\cdot\text{L}^{-1}$ ($-1.25\;\text{mmol}\cdot\text{L}^{-1}$), rebounding sharply in `RE`.
   * End-HIIT blood glucose: $6.11 \to 4.68\;\text{mmol}\cdot\text{L}^{-1}$ ($-1.43\;\text{mmol}\cdot\text{L}^{-1}$).
   * Oral Glucose Tolerance Test (OGTT): **Impaired glucose tolerance and reduced insulin secretion** after `ET`/`MAL`, despite normal/elevated muscle glycogen.

## Mapping the measurements to the model

The two respiration ratios use `legs_Q_mito` because the assay reports respiration per unit of mitochondrial protein. The separate structural test still checks aggregate `legs_AeroCap` during overload and recovery.

This study exposes **two structural gaps** in `models/adaptation.ant`:
1. **Intensity/glycolytic mitochondrial stress is distinct from Pontzer's caloric `SusMS_ceiling`:** $152\;\text{min}\cdot\text{wk}^{-1}$ ($\sim 2.5\;\text{h}\cdot\text{wk}^{-1}$) of HIIT is low in total weekly calories (our model gives `Additive_Scope ≈ 1.82 × BMR`, far below `SusMS_ceiling ≈ 2.63 × BMR`), so `Overtraining_load` stays `0.000` even when 11/11 humans enter mitochondrial maladaptation.
2. **Missing outcome/state variables:**
   * **Intrinsic mitochondrial functional quality (`Q_mito` / IMR)** separate from mitochondrial mass/content (`V_mito`), so `AerobicCapacity = V_mito * Q_mito * ...` can drop transiently during excessive HIIT while `V_mito` stays high and then supercompensate on taper.
   * **Glucose tolerance / insulin sensitivity** and **maladaptive blunting of $\text{HR}_{\max}$ / peak glycolytic lactate** during overreaching.
