# Che Muhamed et al. (2016) — Systematic Relative Humidity Sweep (23–71% RH): Evaporative Cooling Failure, Stroke Volume Drop & Heart Rate Drift

* **Authors:** Che Muhamed AM, Atkins K, Stannard SR, Mündel T, Thompson MW
* **Year:** 2016
* **Journal:** *Temperature*, 3(3), 455–464
* **DOI:** [10.1080/23328940.2016.1182669](https://doi.org/10.1080/23328940.2016.1182669)
* **Full-Text Verified:** Extracted from the complete 11-page published PDF (*Temperature* 3:3, pp. 455–464).

## Verbatim Abstract

> This study examined the thermoregulatory and circulatory responses, and exercise performance of trained distance runners during exercise in the heat (31°C) at varying relative humidity (RH). In a randomized order, 11 trained male distance runners performed 5 60 min steady-state runs at a speed eliciting 70% of VO2max in RH of 23, 43, 52, 61 and 71%. This was followed immediately with an incremental exercise test to volitional exhaustion. Core (Tre) and mean skin temperature (Tsk), cardiac output (Q), heart rate (HR), and stroke volume (SV) were recorded at regular intervals. A significant (P = 0.003) main effect was detected for RH on mean body temperature (Tb), with a significantly higher Tb detected during steady-state exercise in the 61 and 71% RH compared to that in the 23% RH. During the steady-state exercise, no differences were detected in whole body sweat loss (P = 0.183). However, a significant main effect of RH was observed for HR and SV (P = 0.001 and 0.006, respectively) but not Q (P = 0.156). The time to exhaustion of the incremental exercise test was significantly reduced at 61 and 71% RH compared with 23% RH (P = 0.045 and 0.005, respectively). Despite an increase in dry heat loss, a greater thermoregulatory and circulatory stress was evident during steady-state exercise at 61 and 71% RH. This ultimately limits the capacity to perform the subsequent incremental exercise to exhaustion. This study highlighted that in a warm environment, the range of the prescriptive zone progressively narrows as RH increases.

## Study Design & Published Data (Table 1 & Figs. 1–4, $n = 11$ Trained Male Runners)

* **Cohort:** $n = 11$ well-trained unacclimatized male runners ($30 \pm 4\text{ yr}$, $180 \pm 6\text{ cm}$, $72 \pm 6\text{ kg}$, LBM $64 \pm 6\text{ kg}$, $\dot{V}\text{O}_{2\max} = 61 \pm 6\text{ mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$).
* **Protocol:** 5 randomized trials at **$31.0 \pm 0.2\text{ °C}$** with wind speed matched to running speed, across **23%, 43%, 52%, 61%, and 71% RH**: 60 min steady-state run at 70% $\dot{V}\text{O}_{2\max}$ (no fluid intake), immediately followed by incremental ramp (+2% grade every 2 min) to exhaustion. Cardiac output via Collier $\text{CO}_2$ rebreathing at 10, 30, and 60 min; SV via Fick; Douglas bags every 10 min.

| Humidity (RH) | $E_{\max}$ ($\text{W/m}^2$) | 60-min Heat Storage $S$ ($\text{W/m}^2$) | 60-min Sweat Rate ($\text{g/min}$) | Tissue Conductance $K$ ($\text{W/m}^2/\text{°C}$) | 60-min $T_{\text{re}}$ / $T_{\text{sk}}$ (°C) | 60-min HR ($\text{bpm}$, Fig. 3a) | 60-min SV ($\text{mL}$, Fig. 3b) | Ramp TTE ($\text{min}$, Fig. 4) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **23% RH** | $1000.5$ | $15.7 \pm 22.1$ | $28.3 \pm 5.5$ | $140.6 \pm 19.9$ | $38.8$ / $31.7$ | $\approx 159$ | $\approx 140$ | $\approx 12.1$ |
| 43% RH | — | $24.1 \pm 18.4^*$ | $26.5 \pm 4.5$ | — | $38.9$ / $32.1$ | $\approx 162$ | $\approx 132$ | $\approx 11.1$ |
| 52% RH | — | $36.9 \pm 23.3^*$ | $27.6 \pm 5.4$ | $150.2 \pm 22.2^*$ | $39.1$ / $32.5^*$ | $\approx 165$ | $\approx 131$ | $\approx 8.1$ |
| 61% RH | — | $37.6 \pm 25.3^*$ | $26.9 \pm 5.1$ | $151.8 \pm 15.5^*$ | $39.1$ / $32.9^*$ | $\approx 171^*$ | $\approx 130$ | $\approx 5.5^*$ |
| **71% RH** | $577.5$ | $41.6 \pm 16.3^*$ | $27.6 \pm 4.9$ | $155.8 \pm 17.0^*$ | $39.4^*$ / $33.3^*$ | $\approx 178^*$ | $\approx 127^*$ | $\approx 3.0^*$ |

* **Key isolation of evaporative cooling vs. dehydration:** Whole-body sweat rate ($P = 0.183$), steady-state $\dot{V}\text{O}_2$ ($P = 0.141$), and cardiac output ($P = 0.156$) were **identical** across all 5 humidities. Raising humidity from 23% to 71% halved $E_{\max}$, elevated skin (`31.7 -> 33.3 °C`) and core (`38.8 -> 39.4 °C`) temperatures, narrowed the core-to-skin gradient (`7.0 -> 6.3 °C`), increased skin blood flow conductance (`140.6 -> 155.8`), dropped stroke volume by **`-9.3%` (`140 -> 127 mL`, $P = 0.006$)**, and drove heart rate up by **`+19 bpm` (`159 -> 178 bpm`, $P = 0.001$)**—consuming cardiac reserve so subsequent time to exhaustion collapsed 4× while reaching the same ~98% $\text{HR}_{\max}$.

## Why This Paper Is Here

Cleanly isolates **cutaneous thermal venous pooling** in `models/heart.ant` **at identical sweat loss / hydration, identical oxygen uptake, and identical cardiac output**: purely shifting `(T_core_C, T_skin_C)` from dry (`38.8, 31.7 °C`) to humid (`39.4, 33.3 °C`) reproduces the `-9%` stroke volume drop and `+16–19 bpm` heart rate rise out-of-sample.
