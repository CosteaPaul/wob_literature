# Mulholland, Yoder & Wingo (2023) — Cardiovascular Drift (Stroke Volume Drop & Heart Rate Rise) During Heat Stress

* **Authors:** Mulholland AM, Yoder HA, Wingo JE
* **Year:** 2023
* **Journal:** *International Journal of Environmental Research and Public Health*, 20:4580
* **DOI:** [10.3390/ijerph20054580](https://doi.org/10.3390/ijerph20054580)
* **Full-Text Verified:** Extracted from the complete 13-page open-access PDF (*IJERPH* 2023, 20, 4580).

## Verbatim Abstract

> Cardiovascular drift—a progressive increase in heart rate (HR) and decrease in stroke volume (SV) during prolonged exercise—is exacerbated by heat stress and thermal strain, and often accompanied by a decrease in work capacity (indexed as maximal oxygen uptake [VO2max]). To attenuate physiological strain during work in the heat, use of work:rest ratios is recommended by the National Institute for Occupational Safety and Health. The purpose of this study was to test the hypothesis that during moderate work in hot conditions, utilizing the recommended 45:15 min work:rest ratio would result in cardiovascular drift 'accumulating' over consecutive work:rest cycles and accompanying decrements in VO2max. Eight people (5 women; (mean ± SD) age = 25 ± 5 y; body mass = 74.8 ± 11.6 kg; VO2max = 42.9 ± 5.6 mL·kg-1·min-1) performed 120 min of simulated moderate work (201–300 kcal·h-1) in hot conditions (indoor wet-bulb globe temperature = 29.0 ± 0.6 °C). Participants completed two 45:15 min work:rest cycles. Cardiovascular drift was evaluated at 15 and 45 min of each work bout; VO2max was measured after 120 min. On a separate day, VO2max was measured after 15 min under identical conditions for comparison before and after cardiovascular drift occurred. HR increased 16.7% (18 ± 9 beats·min-1, p = 0.004) and SV decreased 16.9% (−12.3 ± 5.9 mL, p = 0.003) between 15 and 105 min, but VO2max was unaffected after 120 min (p = 0.14). Core body temperature increased 0.5 ± 0.2 °C (p = 0.006) over 2 h. Recommended work:rest ratios preserved work capacity but did not prevent the accumulation of cardiovascular and thermal strain.

## Published Table 2A — Cardiovascular Drift During Hot Moderate Work ($n = 8$, Mean $\pm$ SD; 34.3 °C, 55.9% RH, WBGT 29.0 °C)

| Variable | 15 min | 45 min | 75 min | 105 min | 15 → 105 min Change |
| --- | --- | --- | --- | --- | --- |
| Oxygen uptake ($\text{L/min}$) | $1.05 \pm 0.05$ | $1.08 \pm 0.04$ | $1.07 \pm 0.05$ | $1.10 \pm 0.06$ | $+4.8\%$ |
| Cardiac output ($\text{L/min}$) | $7.8 \pm 0.6$ | $7.9 \pm 0.6$ | $7.6 \pm 0.6$ | $7.5 \pm 0.6$ | $-3.8\%$ (defended) |
| **Heart rate ($\text{bpm}$)** | **$110 \pm 22$** | **$122 \pm 24$** | **$122 \pm 24$** | **$128 \pm 26$** | **$+16.7\%$ ($+18 \pm 9\text{ bpm}$, $P=0.004$)** |
| **Stroke volume ($\text{mL}$)** | **$73.1 \pm 14.2$** | **$66.9 \pm 15.1$** | **$64.9 \pm 15.5$** | **$60.7 \pm 13.3$** | **$-16.9\%$ ($-12.3 \pm 5.9\text{ mL}$, $P=0.003$)** |
| Mean body temp $T_b$ (°C) | $36.9 \pm 0.4$ | $37.2 \pm 0.4$ | $37.2 \pm 0.4$ | $37.4 \pm 0.4$ | $+0.5\text{ °C}$ ($T_{gi}$ $+0.5 \pm 0.2\text{ °C}$, $P=0.006$) |

* **Hydration / plasma volume:** Sweat loss $1.2 \pm 0.1\text{ L}$ vs. fluid intake $0.44 \pm 0.30\text{ L}$ ($-0.9\%$ body mass loss, $-7.5\%$ post-GXT plasma volume).

## Why This Paper Is Here

Directly constrains **cutaneous thermal venous pooling** (`c_core_skin`, `c_skin_temp`) and **mild fluid-loss preload reduction** (`BV_scale`) in `models/heart.ant`: rising core and skin temperature plus mild dehydration reduce stroke volume by ~17%, forcing an equal and opposite ~17% upward drift in heart rate to defend cardiac output at constant metabolic workload.
