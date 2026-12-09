# Jacobs & Lundby (2013) — Mitochondria Express Enhanced Quality as Well as Quantity Across Fitness Tiers

* **Authors:** Jacobs RA, Lundby C
* **Year:** 2013
* **Journal:** *Journal of Applied Physiology*, 114(3), 344–350
* **DOI:** [10.1152/japplphysiol.01081.2012](https://doi.org/10.1152/japplphysiol.01081.2012) (PMID: `23221957`)

## Verbatim Abstract

> Changes in skeletal muscle respiratory capacity parallel that of aerobic fitness. It is unknown whether mitochondrial content, alone, can fully account for these differences in skeletal muscle respiratory capacity. The aim of the present study was to examine quantitative and qualitative mitochondrial characteristics across four different groups (n = 6 each), separated by cardiorespiratory fitness. High-resolution respirometry was performed on muscle samples to compare respiratory capacity and efficiency in active, well-trained, highly trained, and elite individuals. Maximal exercise capacity (ml O(2)·min(-1)·kg(-1)) differed across all groups, with mean ± SD values of 51 ± 4, 64 ± 5, 71 ± 2, and 77 ± 3, respectively. Mitochondrial content assessed by citrate synthase activity was higher in elite trained compared with active and well-trained (29 ± 7 vs. 16 ± 4 and 19 ± 4 nmol·min(-1)·mg wet wt(-1), respectively). When normalizing respiration to mitochondrial content, the respiratory capacities during maximal fatty acid oxidation (P = 0.003), maximal state 3 respiration (P = 0.021), and total electron transport system capacity (P = 0.008) improved with respect to maximal exercise capacity. The coupling efficiency of β-oxidation, however, expressed no difference across groups. These data demonstrate the quantitative and qualitative differences that exist in skeletal muscle mitochondrial respiratory capacity and efficiency across individuals that differ in aerobic capacity. Mitochondrial-specific respiration capacities during β-oxidation, maximal oxidative phosphorylation, and electron transport system capacity all correspondingly improve with aerobic capacity, independent of mitochondrial content in human skeletal muscle.

## Why This Paper Is Here: Cross-Cohort Quantity (`V_mito`) AND Chronic Quality (`Q_mito`) Ladder

Across 4 fitness cohorts ($n=6$ each; $\dot{V}\text{O}_{2\max} = 51 \to 64 \to 71 \to 77\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$):
- **Mitochondrial content (CS):** Elite (`29 ± 7`) vs. Recreationally Active (`16 ± 4`) = **`1.81×`** (and `1.53×` vs. Well-Trained `19 ± 4`).
- **Chronic mitochondrial-specific quality (`Q_mito`):** Normalized State 3 / ETS respiration increased with fitness tier (consistent with Nielsen 2017 cristae density plasticity), whereas our current `COHORT_BASELINES` sets `Q_mito = 1.0` across all rested cohorts.
