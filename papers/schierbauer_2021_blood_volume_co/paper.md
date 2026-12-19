# Schierbauer et al. (2021) — Blood Volume, Stroke Volume Surge/Plateau & Cardiac Output Across Graded Cycling

* **Authors:** Schierbauer J, Hoffmeister T, Treff G, Wachsmuth NB, Schmidt WFJ
* **Year:** 2021
* **Journal:** *Frontiers in Physiology*, 12:679232
* **DOI:** [10.3389/fphys.2021.679232](https://doi.org/10.3389/fphys.2021.679232)
* **Full-Text Verified:** Extracted from the complete 10-page open-access PDF (*Front. Physiol.* 12:679232).

## Verbatim Abstract

> We wanted to demonstrate the relationship between blood volume, cardiac size, cardiac output and maximum oxygen uptake (VO2max) and to quantify blood volume shifts during exercise and their impact on oxygen transport. Twenty-four healthy, non-smoking, heterogeneously trained male participants (27 ± 4.6 years) performed incremental cycle ergometer tests to determine VO2max and changes in blood volume and cardiac output. Cardiac output was determined by an inert gas rebreathing procedure. Heart dimensions were determined by 3D echocardiography. Blood volume and hemoglobin mass were determined by using the optimized CO-rebreathing method. The VO2max ranged between 47.5 and 74.1 mL·kg-1·min-1. Heart volume ranged between 7.7 and 17.9 mL·kg-1 and maximum cardiac output ranged between 252 and 434 mL·kg-1·min-1. The mean blood volume decreased by 8% (567 ± 187 mL, p = 0.001) until maximum exercise, leading to an increase in [Hb] by 1.3 ± 0.4 g·dL-1 while peripheral oxygen saturation decreased by 6.1 ± 2.4%. There were close correlations between resting blood volume and heart volume (r = 0.73, p = 0.002), maximum blood volume and maximum cardiac output (r = 0.68, p = 0.001), and maximum cardiac output and VO2max (r = 0.76, p < 0.001). An increase in maximum blood volume by 1,000 mL was associated with an increase in maximum stroke volume by 25 mL and in maximum cardiac output by 3.5 L·min-1. In conclusion, blood volume markedly decreased until maximal exhaustion, potentially affecting the stroke volume response during exercise. Simultaneously, hemoconcentrations maintained the arterial oxygen content and compensated for the potential loss in maximum cardiac output. Therefore, a large blood volume at rest is an important factor for achieving a high cardiac output during exercise and blood volume shifts compensate for the decrease in peripheral oxygen saturation, thereby maintaining a high arteriovenous oxygen difference.

## Published Table 3 — Seated Rest to Maximal Cycling Hemodynamics ($n = 24$, Mean $\pm$ SD)

| Stage | $\dot{V}\text{O}_2$ ($\text{L/min}$) | $\dot{Q}$ ($\text{L/min}$) | Stroke Volume ($\text{mL}$) | Heart Rate ($\text{bpm}$) | $a\text{-}v\text{O}_2$ diff ($\text{mL/dL}$) | $[\text{Hb}]_{\text{ven}}$ ($\text{g/dL}$) | $S_{p\text{O}_2}$ (%) | $C_{a\text{O}_2}$ ($\text{mL/dL}$) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seated Rest | — | $6.2 \pm 1.8$ | $94 \pm 15.2$ | $65 \pm 11.1$ | — | $15.0 \pm 0.7$ | $97.5 \pm 0.7$ | $20.3 \pm 0.7$ |
| 60% $P_{\max}$ | $3.15 \pm 0.35$ | $21.0 \pm 3.1$ | $150 \pm 27.4$ | $142 \pm 11.0$ | $15.0 \pm 1.2$ | $15.5 \pm 0.5$ | $94.5 \pm 2.1$ | $20.4 \pm 0.8$ |
| 100% $P_{\max}$ | $4.62 \pm 0.48$ | $26.1 \pm 4.4$ | $147 \pm 30.4$ | $189 \pm 8.7$ | $17.9 \pm 1.7$ | $16.2 \pm 0.6$ | $91.4 \pm 3.2$ | $20.6 \pm 1.1$ |

* **Cross-sectional blood volume slope (p. 4–5):** $+1{,}000\text{ mL}$ blood volume ($\sim +16.7\%$) $\implies$ $+25.1\text{ mL}$ maximal stroke volume ($\sim +17\%$) and $+3.5\text{ L/min}$ maximal cardiac output ($\sim +13.4\%$).
* **Cohort mean baseline (Table 1–2):** $n = 24$ males, $27.0 \pm 4.6\text{ yr}$, $77.8 \pm 8.5\text{ kg}$, $\dot{V}\text{O}_{2\max} = 59.8 \pm 6.6\text{ mL/kg/min}$, $\text{Hb}_{\text{mass}} = 980 \pm 124\text{ g}$, heart volume $1{,}101 \pm 213\text{ mL}$.

## Why This Paper Is Here

Directly constrains three core emergent properties of `models/heart.ant`:
1. **Seated rest-to-submaximal stroke volume surge (+50–60%):** via leg skeletal muscle venous pumping + sympathetic contractility + full chamber preload filling (`94 -> 150 mL`).
2. **Submaximal-to-maximal stroke volume plateau:** via high-HR diastolic filling-time taper (`150 -> 147 mL`).
3. **Blood volume → stroke volume & maximal cardiac output sensitivity (`BV_scale` → `f_bv`).**
