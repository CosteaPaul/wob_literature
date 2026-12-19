# Knight et al. (1993) — Hyperoxia Increases Maximal Leg $\text{O}_2$ Delivery & $\dot{V}\text{O}_{2\max}$

* **Authors:** Knight DR, Schaffartzik W, Poole DC, Hogan MC, Bebout DE, Wagner PD
* **Year:** 1993
* **Journal:** *Journal of Applied Physiology*, 75(6), 2586–2594
* **DOI:** [10.1152/jappl.1993.75.6.2586](https://doi.org/10.1152/jappl.1993.75.6.2586) (PMID: `8125878`)

## Verbatim Abstract

> We studied O2 transport in the leg to determine if hyperoxia will increase the maximal rate of O2 uptake (VO2max) in exercising muscle. An increase in inspired O2 fraction (FIO2) from 0.21 to 1.00 was postulated to have the following effects: 1) increase the leg VO2max by approximately 5-10%; 2) increase the maximal O2 delivery [arterial O2 concentration x flow (CaO2 . Q)] by approximately 10%; and 3) raise the leg VO2max in proportion to both the femoral venous PO2 and mean leg capillary PO2. To test these hypotheses, 11 men performed cycle exercise to the highest work rates (WRmax) they could achieve while breathing 100% O2 (hyperoxia), 21% O2 (normoxia), and 12% O2 (hypoxia). Leg VO2 was derived from duplicate measurements of femoral venous blood flow and CaO2 and femoral venous blood O2 concentrations (CvO2) at 20, 35, 50, 92, and 100% WRmax in each FIO2. Femoral venous leg Q (Qleg) was measured by the constant-infusion thermodilution technique, and leg O2 uptake (VO2) was determined by the Fick principle [VO2 = Qleg(CaO2 - CvO2)]. Leg VO2max was the mean of duplicate values of VO2 at 100% WRmax for each FIO2. Hyperoxia increased leg VO2max by 8.1% (P = 0.016) and maximal O2 delivery by 10.9% (P = 0.05) without changing Qleg. There was a significant increase in femoral venous PO2 (P < 0.001) that was proportionally greater than the increase in leg VO2max. The results support our first and second hypotheses, providing direct evidence that in normal subjects leg VO2max is limited by O2 supply during normoxia.

## Why This Paper Is Here: Acute Hyperoxia/Hypoxia Bottleneck Test in `main.ant`

Knight et al. (1993) directly perturbed arterial $\text{O}_2$ content via inspired gas ($12\%$, $21\%$, and $100\%\;\text{O}_2$) during maximal cycling in 11 healthy men:

1. **Hemoglobin-saturated hyperoxic delivery (`+10.9%`):** Breathing $100\%\;\text{O}_2$ raised convective $\text{O}_2$ delivery ($C_{a\text{O}_2} \cdot \dot{Q}$) by `+10.9%` (full $S_{a\text{O}_2}$ + dissolved plasma $\text{O}_2$) without changing leg blood flow.
2. **Supply-dependent $\dot{V}\text{O}_{2\max}$ gain (`+8.1%`):** Maximal leg $\dot{V}\text{O}_2$ rose by `+8.1%` (slightly less than the `+10.9%` delivery gain, with femoral venous $P_{\text{O}_2}$ rising), directly testing the convective-vs-mitochondrial bottleneck in `models/main.ant`.
