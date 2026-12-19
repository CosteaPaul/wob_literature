# Lee et al. (2016) — 10-Day Heat Acclimation (Plasma Volume Expansion, Lower Core Temp & Reduced Exercise Heart Rate)

* **Authors:** Lee BJ, Miller A, James RS, Thake CD
* **Year:** 2016
* **Journal:** *Frontiers in Physiology*, 7:78
* **DOI:** [10.3389/fphys.2016.00078](https://doi.org/10.3389/fphys.2016.00078)
* **Full-Text Verified:** Extracted from the complete 15-page open-access PDF (*Front. Physiol.* 7:78).

## Verbatim Abstract

> Background: The potential for cross acclimation between environmental stressors is not well understood. Thus, the aim of this investigation was to determine the effect of fixed-workload heat or hypoxic acclimation on cellular, physiological, and performance responses during post acclimation hypoxic exercise in humans.
> Method: Twenty-one males (age 22 ± 5 years; stature 1.76 ± 0.07 m; mass 71.8 ± 7.9 kg; VO2 peak 51 ± 7 mL.kg-1.min-1) completed a cycling hypoxic stress test (HST) and self-paced 16.1 km time trial (TT) before (HST1, TT1), and after (HST2, TT2) a series of 10 daily 60 min training sessions (50% N VO2 peak) in control (CON, n = 7; 18°C, 35% RH), hypoxic (HYP, n = 7; fraction of inspired oxygen = 0.14, 18°C, 35% RH), or hot (HOT, n = 7; 40°C, 25% RH) conditions.
> Results: TT performance in hypoxia was improved following both acclimation treatments, HYP (-3:16 ± 3:10 min:s; p = 0.0006) and HOT (-2:02 ± 1:02 min:s; p = 0.005), but unchanged after CON (+0:31 ± 1:42 min:s). Resting monocyte heat shock protein 72 (mHSP72) increased prior to HST2 in HOT (62 ± 46%) and HYP (58 ± 52%), but was unchanged after CON (9 ± 46%), leading to an attenuated mHSP72 response to hypoxic exercise in HOT and HYP HST2 compared to HST1 (p < 0.01). Changes in extracellular hypoxia-inducible factor 1-α followed a similar pattern to those of mHSP72. Physiological strain index (PSI) was attenuated in HOT (HST1 = 4.12 ± 0.58, HST2 = 3.60 ± 0.42; p = 0.007) as a result of a reduced HR (HST1 = 140 ± 14 b.min-1; HST2 131 ± 9 b.min-1 p = 0.0006) and Trectal (HST1 = 37.55 ± 0.18°C; HST2 37.45 ± 0.14°C; p = 0.018) during exercise. Whereas PSI did not change in HYP (HST1 = 4.82 ± 0.64, HST2 4.83 ± 0.63).
> Conclusion: Heat acclimation improved cellular and systemic physiological tolerance to steady state exercise in moderate hypoxia. Additionally we show, for the first time, that heat acclimation improved cycling time trial performance to a magnitude similar to that achieved by hypoxic acclimation.

## Published Table 1 & Table 3 — 10-Day Heat Acclimation (HOT Group, $n = 7$, 40 °C / 25% RH, 60 min/day at 50% $\dot{V}\text{O}_{2\text{peak}}$)

| Variable | Day 1 (HOT) | Day 10 (HOT) | Change ($P$) |
| --- | --- | --- | --- |
| Plasma volume fraction (%) | $55.9 \pm 2.3$ | $59.3 \pm 2.2$ | $+6.1\%$ relative ($P < 0.01$; $+3.4\text{--}4\%$ total blood volume) |
| Hemoglobin ($\text{g/dL}$) | $15.5 \pm 1.0$ | $14.8 \pm 0.9$ | $-4.5\%$ hemodilution ($P < 0.05$) |
| Resting rectal temp (°C) | $37.19 \pm 0.12$ | $36.93 \pm 0.26$ | $-0.26\text{ °C}$ ($P < 0.01$) |
| Mean exercise rectal temp (°C) | $38.26 \pm 0.11$ | $37.72 \pm 0.18$ | $-0.54\text{ °C}$ ($P < 0.01$) |
| Resting heart rate ($\text{bpm}$) | $78 \pm 15$ | $67 \pm 11$ | $-11\text{ bpm}$ ($d = -0.73$) |
| **Mean exercise heart rate ($\text{bpm}$)** | **$151 \pm 11$** | **$137 \pm 12$** | **$-14\text{ bpm}$ ($P < 0.05$)** |
| Sweat loss ($\Delta$ body mass, kg) | $1.01 \pm 0.60$ | $1.90 \pm 0.31$ | $+88\%$ ($P < 0.01$) |

* **Cross-acclimation in normobaric hypoxia (Table 3, HST1 vs. HST2 at identical $\dot{V}\text{O}_2 = 1.60\text{ L/min}$):** Exercise heart rate dropped **$-9\text{ bpm}$** (`140 -> 131 bpm`, $P = 0.006$), stroke volume rose **`99 -> 103 mL`** (`+4%`), cardiac output stayed constant (`13.8 -> 13.5 L/min`), and rectal temperature dropped (`37.55 -> 37.40 °C`). Control group (18 °C) had zero change in plasma volume or exercise heart rate (`135 -> 135 bpm`).

## Why This Paper Is Here

Directly tests **heat acclimation's dual cardiovascular mechanism** in `models/heart.ant`: plasma volume expansion (`BV_scale`) + lower exercising core/skin temperature (`T_core_C`, `T_skin_C`) raise stroke volume and cut submaximal heart rate by `-14 bpm` at identical fixed cycling power without requiring an ad-hoc heat-training HR term.
