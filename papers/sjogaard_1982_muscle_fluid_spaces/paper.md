# Sjøgaard & Saltin (1982) — Muscle Fluid Spaces & Intracellular-to-Interstitial Lactate Gradient

* **Authors:** Sjøgaard G, Saltin B
* **Year:** 1982
* **Journal:** *The American journal of physiology*, 243(3), R271-80
* **DOI:** [10.1152/ajpregu.1982.243.3.R271](https://doi.org/10.1152/ajpregu.1982.243.3.R271) (PMID: `7114288`)

## Verbatim Abstract

> A method was established to analyze the extracellular water space (H2Oe) in small muscle tissue samples as [3H]inulin distribution space. After initial experiments on rats, the method was applied on 13 men and 6 women. Muscles with different fiber compositions (soleus, S; vastus lateralis, (VL; gastrocnemius, G; triceps brachii, TB) were studied at rest. The total water content was the same for all muscles, 320 (313-330) ml/100 g dry wt. However, differences were demonstrated for H2Oe, with 26-34 ml/100 g dry wt in VL and 38-54 ml/100 g dry wt in S, (P less than 0.05); the values for G and TB were in between those for VL and S. The differences in H2Oe were not related to the fiber composition of the muscles. During 3 x 3 min of intense bicycle exercise demanding about 120% VO2 max (6 men), total water content increased in VL from 313 to 359 ml/100 g dry wt and H2Oe increased from 34 to 60 ml/100 g dry wt (P less than 0.05), In TB, which is relatively inactive during bicycle exercise, no such changes occurred. The calculated intracellular lactate concentration increased in VL from 5.7 to 30.6 mmol/l H2Oi. The extracellular lactate concentration amounted to 13.6 mmol/l H2Oe at the end of exercise. The concentration gradient for lactate of 2 from intra- to extracellular space favored a flux of water to the intracellular space. The relative large increase in H2Oe may then be caused by a hydrostatic rather than an osmotic factor.U

## Key Details Used in Our Model

The 270 W bouts use the shared cycling power distribution. This is commanded power: the leg drive saturates at its reference maximum, so the replay does not establish that the target workload was achieved.

1. **Extracellular-to-Intracellular Water Ratio (`f_interstitial = 0.16`):**
   * $[\text{}^3\text{H}]\text{inulin}$ space in human vastus lateralis rises from $34\;\text{mL}/100\;\text{g dw}$ ($0.122 \times \text{H}_2\text{O}_i$) at rest to $60\;\text{mL}/100\;\text{g dw}$ ($0.201 \times \text{H}_2\text{O}_i$) during $3 \times 3\;\text{min}$ cycling at $120\%\;\dot{V}\text{O}_{2\max}$ (`f_interstitial = 0.16`).
2. **Emergent $\sim 2:1$ Intracellular-to-Extracellular Lactate Gradient:**
   * After $3 \times 3\;\text{min}$ at $120\%\;\dot{V}\text{O}_{2\max}$, vastus lateralis intracellular lactate reaches $30.6\;\text{mmol/L H}_2\text{O}_i$ versus $13.6\;\text{mmol/L H}_2\text{O}_e$ in interstitial water ($\sim 2.25\times$ gradient), emerging directly from `Km_MCT4 = 28 mM` and `f_interstitial = 0.16`.
