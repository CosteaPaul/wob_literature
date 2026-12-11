# Beneke & von Duvillard (1996) — Maximal Lactate Steady State (MLSS) in Rowing

* **Authors:** Beneke R, von Duvillard SP
* **Year:** 1996
* **Journal:** *Medicine & Science in Sports & Exercise*, 28(2), 241–246
* **DOI:** [10.1097/00005768-199602000-00013](https://doi.org/10.1097/00005768-199602000-00013) (PMID: `8775160`)

## Verbatim Abstract

> Maximal lactate steady state (MLSS) refers to the upper limit of blood lactate concentration indicating an equilibrium between lactate production and lactate elimination during constant workload. The aim of the present study was to investigate whether different levels of MLSS may explain different blood lactate concentration (BLC) levels at submaximal workload in the sports events of rowing, cycling, and speed skating. Eleven rowers (mean +/- SD, age 20.1 +/- 1.5 yr, height 188.7 +/- 6.2 cm, weight 82.7 +/- 8.0 kg), 16 cyclists and triathletes (age 23.6 +/- 3.0 yr, height 181.4 +/- 5.6 cm, weight 72.5 +/- 6.2 kg), and 6 speed skaters (age 23.3 +/- 6.6 yr, height 179.5 +/- 7.5 cm, weight 73.2 +/- 5.6 kg) performed an incremental load test to determine maximal workload and several submaximal 30-min constant workloads for MLSS measurement on a rowing ergometer, a cycle ergometer, and on a speed-skating track. Maximal workload was higher (P < or = 0.05) in rowing (416.8 +/- 46.2 W) than in cycling (358.6 +/- 34.4 W) and speed skating (383.5 +/- 40.9 W). The level of MLSS differed (P < or = 0.001) in rowing (3.1 +/- 0.5 mmol.l-1), cycling (5.4 +/- 1.0 mmol.l-1), and in speed skating (6.6 +/- 0.9 mmol.l-1). MLSS workload was higher (P < or = 0.05) in rowing (316.2 +/- 29.9 W) and speed skating (300.5 +/- 43.8 W) than in cycling (257.8 +/- 34.6 W). No differences (P > 0.05) in MLSS workload were found between speed skating and rowing. MLSS workload intensity as related to maximal workload was independent (P > 0.05) of the sports event: 76.2% +/- 5.7% in rowing, 71.8% +/- 4.1% in cycling, and 78.1% +/- 4.4% in speed skating. Changes in MLSS do not respond with MLSS workload, the MLSS workload intensity, or with the metabolic profile of the sports event. The observed differences in MLSS and MLSS workload may correspond to the sport-specific mass of working muscle.

## Key Details Used in Our Model

1. **Rowing Maximal Lactate Steady State (`Km_sys_lac`, `k_mct4`, `k_mct1`):**
   * In trained rowers ($188.7 \pm 6.2\;\text{cm}$, $82.7 \pm 8.0\;\text{kg}$), MLSS occurs at a blood lactate concentration of **$3.1 \pm 0.5\;\text{mmol}\cdot\text{L}^{-1}$** (`Km_sys_lac = 4.0 mM`) and a mechanical power output of **$316.2 \pm 29.9\;\text{W}$** ($76.2 \pm 5.7\%$ of maximal incremental aerobic power $416.8 \pm 46.2\;\text{W}$, modeled as `M_MaxPower = 450 W`).
2. **Sub-MLSS vs. Supramaximal Rowing Domains:**
   * Below MLSS (`24 SPM, 50% Leg Activation`, $\sim 252\;\text{W}$), blood lactate stays $\le 3.1\;\text{mM}$, heart rate stabilizes in the aerobic zone ($130\text{–}168\;\text{bpm}$), and leg fractional power stays $\ge 0.80$ over 200 strokes.
   * Well above maximal aerobic power (`48 SPM, 100% Leg Activation`, $\sim 684\;\text{W}$), the athlete is buffered by PCr through stroke 15 ($\ge 0.70$ fractional power) and blows up by stroke 40 ($\le 0.25$ fractional power).

The literature scorecard checks only the model parameters. The rowing protocols are
separate optional biomechanical checks, not measurements from this paper. Run them
explicitly with `WOB_SPORTS_ROOT` pointing to the sports repository.
Run pytest from that repository so its `utils` package is imported. These optional
checks are not part of the physiology-only scorecard.
