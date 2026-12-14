# Bergman et al. (1999) — Endurance Training & Arterial Lactate at Absolute vs. Relative Workloads

* **Authors:** Bergman BC, Wolfel EE, Butterfield GE, Lopaschuk GD, Casazza GA, Horning MA, Brooks GA
* **Year:** 1999
* **Journal:** *Journal of applied physiology (Bethesda, Md. : 1985)*, 87(5), 1684-96
* **DOI:** [10.1152/jappl.1999.87.5.1684](https://doi.org/10.1152/jappl.1999.87.5.1684) (PMID: `10562610`)

## Verbatim Abstract

> We evaluated the hypotheses that endurance training decreases arterial lactate concentration ([lactate](a)) during continuous exercise by decreasing net lactate release () and appearance rates (R(a)) and increasing metabolic clearance rate (MCR). Measurements were made at two intensities before [45 and 65% peak O(2) consumption (VO(2 peak))] and after training [65% pretraining VO(2 peak), same absolute workload (ABT), and 65% posttraining VO(2 peak), same relative intensity (RLT)]. Nine men (27.4 +/- 2.0 yr) trained for 9 wk on a cycle ergometer, 5 times/wk at 75% VO(2 peak). Compared with the 65% VO(2 peak) pretraining condition (4.75 +/- 0.4 mM), [lactate](a) decreased at ABT (41%) and RLT (21%) (P < 0.05). decreased at ABT but not at RLT. Leg lactate uptake and oxidation were unchanged at ABT but increased at RLT. MCR was unchanged at ABT but increased at RLT. We conclude that 1) active skeletal muscle is not solely responsible for elevated [lactate](a); and 2) training increases leg lactate clearance, decreases whole body and leg lactate production at a given moderate-intensity power output, and increases both whole body and leg lactate clearance at a high relative power output.

## Key Details Used in Our Model

The pre-training replay uses the simulated cohort's initial state and both post-training bouts use its final state. Relative power scales with the predicted VO2peak fold, an approximation rather than a direct oxygen match.

1. **Simultaneous Absolute (`ABT`) and Relative (`RLT`, $65\%\;\dot{V}\text{O}_{2\text{peak}}$) Arterial Lactate Reduction:**
   * After $9\;\text{wk}$ of cycle endurance training ($5\times/\text{wk}$ at $75\%\;\dot{V}\text{O}_{2\text{peak}}$), arterial blood $[\text{lactate}]$ decreases both at the **same absolute workload (`ABT`, $-41\%$)** and at the **higher post-training $65\%\;\dot{V}\text{O}_{2\text{peak}}$ relative workload (`RLT`, $-21\%$)** because peripheral mitochondrial biogenesis (`V_mito`) outpaces central $\dot{V}\text{O}_{2\max}$ expansion (`VO2_max_scale`).
