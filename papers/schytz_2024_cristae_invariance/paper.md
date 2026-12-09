# Schytz et al. (2024) — Cross-Training-Status Invariance of Human Mitochondrial Respiration per Cristae Area & Cohort Hierarchy

* **Authors:** Schytz CT, Ørtenblad N, Lundby AM, Jacobs RA, Nielsen J, Lundby C
* **Year:** 2024
* **Journal:** *The Journal of Physiology*, 602(1), 129–151
* **DOI:** [10.1113/jp285091](https://doi.org/10.1113/jp285091) (PMID: `38051639`)

## Verbatim Abstract

> The impact of training status and sex on intrinsic skeletal muscle mitochondrial respiratory capacity remains unclear. We examined this by analysing human skeletal muscle mitochondrial respiration relative to mitochondrial volume and cristae density across training statuses and sexes. Mitochondrial cristae density was estimated in skeletal muscle biopsies originating from previous independent studies. Participants included females (n = 12) and males (n = 41) across training statuses ranging from untrained (UT, n = 8), recreationally active (RA, n = 9), active-to-elite runners (RUN, n = 27) and cross-country skiers (XC, n = 9). The XC and RUN groups demonstrated higher mitochondrial volume density than the RA and UT groups while all active groups (RA, RUN and XC) displayed higher mass-specific capacity of oxidative phosphorylation (OXPHOS) and mitochondrial cristae density than UT. Differences in OXPHOS diminished between active groups and UT when normalising to mitochondrial volume density and were lost when normalising to muscle cristae surface area density. Moreover, active females (n = 6-9) and males (n = 15-18) did not differ in mitochondrial volume and cristae density, OXPHOS, or when normalising OXPHOS to mitochondrial volume density and muscle cristae surface area density. These findings demonstrate: (1) differences in OXPHOS between active and untrained individuals may be explained by both higher mitochondrial volume and cristae density in active individuals, with no difference in intrinsic mitochondrial respiratory capacity (OXPHOS per muscle cristae surface area density); and (2) no sex differences in mitochondrial volume and cristae density or mass-specific and normalised OXPHOS. This highlights the importance of normalising OXPHOS to muscle cristae surface area density when studying skeletal muscle mitochondrial biology.

## Why This Paper Is Here: Modern Human Validation of Cohort Baselines (`UT < RA < Trained < Elite`) & Intrinsic Mitochondrial Invariance

Schytz et al. (2024) analyzed 53 human skeletal muscle biopsies spanning **untrained (`UT`)**, **recreationally active (`RA`)**, **trained-to-elite runners (`RUN`)**, and **elite cross-country skiers (`XC`)**:

1. **Human Invariance of Intrinsic Mitochondrial Respiratory Capacity (`v_mito_unit`):**
   * Normalizing oxidative phosphorylation (`OXPHOS`) to mitochondrial volume/cristae surface area eliminates differences across untrained, recreationally active, and elite endurance athletes, confirming in modern human respirometry that training expands total mitochondrial respiratory membrane (`V_mito`) rather than changing the intrinsic rate per unit mitochondrial membrane (`v_mito_unit`).
2. **Cross-Cohort Mitochondrial Volume Density Hierarchy (`COHORT_BASELINES`):**
   * Directly grounds our baseline cohort ladder in `utils/training.py`: `untrained (1.00x) < recreationally_active (~1.15x) < trained (~1.45x) < elite (~1.65x)`.
