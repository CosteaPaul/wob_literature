# Casey et al. (1996) — Creatine Supplementation & Type II Sprint Bioenergetics

The compressed assay uses the pure Type II endpoint (`alpha_slow=0`) at maximal drive and fixed oxygen availability, not a mixed-muscle average.

* **Authors:** Casey A, Constantin-Teodosiu D, Howell S, Hultman E, Greenhaff PL
* **Year:** 1996
* **Journal:** *The American journal of physiology*, 271(1 Pt 1), E31-7
* **DOI:** [10.1152/ajpendo.1996.271.1.E31](https://doi.org/10.1152/ajpendo.1996.271.1.E31) (PMID: `8760078`)

## Verbatim Abstract

> Nine male subjects performed two bouts of 30-s maximal isokinetic cycling before and after ingestion of 20 g creatine (Cr) monohydrate/day for 5 days. Cr ingestion produced a 23.1 +/- 4.7 mmol/kg dry matter increase in the muscle total creatine (TCr) concentration. Total work production during bouts 1 and 2 increased by approximately 4%, and the cumulative increases in both peak and total work production over the two exercise bouts were positively correlated with the increase in muscle TCr. Cumulative loss of ATP was 30.7 +/- 12.2% less after Cr ingestion, despite the increase in work production. Resting phosphocreatine (PCr) increased in type I and II fibers. Changes in PCr before exercise bouts 1 and 2 in type II fibers were positively correlated with changes in PCr degradation during exercise in this fiber type and changes in total work production. The results suggest that improvements in performance were mediated via improved ATP resynthesis as a consequence of increased PCr availability in type II fibers.

## Key Details Used in Our Model

1. **Total Creatine Pool Perturbation (`+18.3%` `[PCr]_0 + [Cr]_0`):**
   * Oral creatine loading ($20\;\text{g/day} \times 5\;\text{d}$) elevates muscle total creatine by $23.1 \pm 4.7\;\text{mmol/kg dm}$ ($\approx +18.3\%$ above $\sim 126\;\text{mmol/kg dm}$ baseline) without altering intrinsic mitochondrial or glycolytic enzyme capacities.
2. **Mass-Action Creatine Kinase Buffering vs. Purine Deamination (`AMPD1`):**
   * Expanding the resting $\text{PCr} + \text{Cr}$ pool by $+18.3\%$ in Type II fibers (`Fast` pool) reduces relative sprint $\text{ATP}$ loss by $\sim 31\%$ (reported: $30.7 \pm 12.2\%$) and increases post-sprint remaining $\text{PCr}$ and cumulative force output purely via Creatine Kinase equilibrium ($\text{PCr} + \text{ADP} \leftrightarrow \text{Cr} + \text{ATP}$).
   * Note on mechanism separation: because `MuscleCell` conserves $[\text{ATP}] + [\text{ADP}]$ without irreversible $\text{AMP}$ deaminase ($\text{AMP} \to \text{IMP} + \text{NH}_3$), relative $\Delta\text{ATP}$ sparing is captured directly by CK mass action whereas millimolar absolute $\text{ATP} \to \text{IMP}$ depletion during Wingate sprints reflects purine deamination rather than CK rate constants.
