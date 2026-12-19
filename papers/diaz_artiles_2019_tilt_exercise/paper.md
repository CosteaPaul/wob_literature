# Diaz-Artiles et al. (2019) — Orthostatic Tilt Posture & Leg Venous Pump Effects on Resting and Cycling Heart Rate

* **Authors:** Diaz-Artiles A, Navarro Tichell P, Perez F
* **Year:** 2019
* **Journal:** *Frontiers in Physiology*, 10:720
* **DOI:** [10.3389/fphys.2019.00720](https://doi.org/10.3389/fphys.2019.00720)
* **Full-Text Verified:** Extracted from the complete 15-page open-access PDF (*Front. Physiol.* 10:720).

## Verbatim Abstract

> After more than 50 years of spaceflight, we still do not know what is the appropriate range of gravity levels that are required to maintain normal physiological function in humans. This research effort aimed to investigate musculoskeletal, cardiovascular, and pulmonary responses between 0 and 1 g. A human experiment was conducted to investigate acute physiological outcomes to simulated altered-gravity with and without ergometer exercise using a head-down tilt (HDT)/head-up tilt (HUT) paradigm. A custom tilting platform was built to simulate multiple gravitational loads in the head-to-toe direction (Gz) by tilting the bed to the appropriate angle. Gravity levels included: Microgravity (-6° HDT), Moon (0.17g-Gz at +9.5° HUT), Mars (0.38g-Gz at +22.3° HUT), and Earth (1g-Gz at +90° upright). Fourteen healthy subjects performed an exercise protocol at each simulated gravity level that consisted of three work rates (50W, 75W, 100W) while maintaining a constant cycling rate of 90 rpm. Multiple cardiopulmonary variables were gathered, including volume of oxygen uptake (VO2), volume of carbon dioxide output (VCO2), pulmonary ventilation (VE), tidal volume (VT), respiratory rate (Rf), blood pressure, and heart rate (HR) using a portable metabolic system and a brachial blood pressure cuff. Foot forces were also measured continuously during the protocol. Exercise data were analyzed with repeated-measures ANOVA with Bonferroni correction for multiple comparisons, and regression models were fitted to the experimental data to generate dose-response curves as a function of simulated AG-levels and exercise intensity. Posture showed a main effect in all variables except for systolic blood pressure. In particular, VO2, VCO2, VE, VT, Rf, and HR showed average changes across exercise conditions between Microgravity and 1 g (i.e., per unit of simulated AG) of -97.88 mL/min/g, -95.10 mL/min/g, -3.95 L/min/g, 0.165 L/g, -5.33 breaths/min/g, and 5.05 bpm/g, respectively. In the case of VO2, further pairwise comparisons did not show significant differences between conditions, which was consistent with previous studies using supine and HDT postures. For all variables (except HR), comparisons between Mars and Earth conditions were not statistically different, suggesting that ergometer exercise at a gravitational stress comparable to Mars gravity (~3/8 g) could provide similar physiological stimuli as cycling under 1 g on Earth.

## Study Design & Published Dose-Response Model (Table 2, p. 8)

* **Cohort:** $n = 14$ healthy young adults (12 male, 2 female; age $23.5 \pm 3.5\text{ yr}$, height $177.6 \pm 8.0\text{ cm}$, mass $71.9 \pm 7.8\text{ kg}$).
* **Within-subject tilt & cycling protocol:** 4 postures ($-6^\circ$ HDT $= -0.10\text{ g}$, $+9.5^\circ$ HUT $= 0.17\text{ g}$, $+22.3^\circ$ HUT $= 0.38\text{ g}$, $+90^\circ$ upright $= 1.00\text{ g}$) $\times$ 4 workloads (`0 W` rest, `50 W`, `75 W`, `100 W` at 90 rpm, 7 min per stage).
* **Table 2 Mixed-Effects Heart Rate Regression ($P < 0.05$ for all kept terms):**
  $$\text{HR (bpm)} = 70.29 + 15.46\,g^2 + 1.025\,\text{WR} - 0.003\,\text{WR}^2 - 0.185\,g\cdot\text{WR}$$
  * At **rest (`0 W`)**, moving from $-6^\circ$ head-down tilt ($g \approx 0$) to $+90^\circ$ upright ($g = 1.0$) increases heart rate by **`+15.5 bpm`** (`70.3 -> 85.8 bpm`) due to gravitational venous pooling lowering ventricular preload and stroke volume.
  * During **dynamic leg cycling**, the significant negative posture $\times$ workload interaction (`-0.185 bpm/g/W`) reflects the **leg skeletal muscle venous pump** clearing pooled venous blood back to the heart: the upright-vs-HDT heart rate gap shrinks from **`+15.5 bpm`** at rest down to **`+6.2 bpm`** at `50 W` and **`+1.6 bpm`** at `75 W`, with an average exercise difference of **`+5.05 bpm/g`**.

## Why This Paper Is Here

Directly constrains the **orthostatic venous pooling** (`c_ortho`) and **leg skeletal muscle venous pump** (`k_pump`) laws in `models/heart.ant` across a continuous gravitational tilt sweep (`-0.10` to `1.00`) from rest through `100 W` cycling.
