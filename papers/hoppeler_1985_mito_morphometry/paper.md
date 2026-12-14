# Hoppeler et al. (1985) — Endurance Training, Vastus Lateralis Mitochondrial Morphometry & Global Aerobic Scaling

* **Authors:** Hoppeler H, Howald H, Conley K, Lindstedt SL, Claassen H, Vock P, Weibel ER
* **Year:** 1985
* **Journal:** *Journal of Applied Physiology*, 59(2), 320–327
* **DOI:** [10.1152/jappl.1985.59.2.320](https://doi.org/10.1152/jappl.1985.59.2.320) (PMID: `4030584`)

## Verbatim Abstract

> The adaptation of muscle structure, power output, and mass-specific rate of maximal O2 consumption (VO2max/Mb) with endurance training on bicycle ergometers was studied for five male and five female subjects. Biopsies of vastus lateralis muscle and VO2max determinations were made at the start and end of 6 wk of training. The power output maintained on the ergometer daily for 30 min was adjusted to achieve a heart rate exceeding 85% of the maximum for two-thirds of the training session. It is proposed that the observed preferential proliferation of subsarcolemmal vs. interfibrillar mitochondria and the increase in intracellular lipid deposits are two possible mechanisms by which muscle cells adapt to an increased use of fat as a fuel. The relative increase of VO2max/Mb (14%) with training was found to be smaller by more than twofold than the relative increase in maximal maintained power (33%) and the relative change in the volume density of total mitochondria (+40%). However, the calculated VO2 required at an efficiency of 0.25 to produce the observed mass-specific increase in maximal maintained power matched the actual increase in VO2max/Mb (8.0 and 6.5 ml O2 X min-1 X kg-1, respectively). These results indicate that despite disparate relative changes the absolute change in aerobic capacity at the local level (maintained power) can account for the increase in aerobic capacity observed at the general level (VO2max).

## Why This Paper Is Here: Vastus Lateralis Training Biogenesis & Maintained Aerobic Power

The 230 W structural comparison replays the same cycling power shares with the simulated initial and final cohort states. Capillary growth is a calibration target for the shared synthesis rate.

Hoppeler et al. (1985) biopsied a single muscle (**m. vastus lateralis** at midthigh level) in 5 male and 5 female previously untrained humans before and after 6 weeks of cycle ergometer training (30 min/day, 5 days/week at $>85\%$ $\text{HR}_{\max}$):

1. **Vastus Lateralis Mitochondrial Volume Density & Training Biogenesis (`athlete_mito_scale`):**
   * In Table 3, total mitochondrial volume density $V_V(\text{mt,f})$ in *vastus lateralis* increased by **$+40\%$** overall (from $4.33 \pm 0.26\%$ to $6.08 \pm 0.32\%$ for M+F combined; $3.92 \to 5.60\%$ in males, $4.74 \to 6.55\%$ in females).
   * In `models/main.ant`, `athlete_mito_scale` (default `1.0` for the untrained baseline, `1.40` after 6 weeks of endurance training) scales `Slow_N_mito` and `Fast_N_mito` across the model's muscle modules while preserving each muscle's internal Slow-to-Fast mitochondrial ratio. *(Note: Cross-muscle invariance of intrinsic mitochondrial respiration per unit mitochondrial volume is established separately in [`schwerzmann_1989_mito_oxidative_capacity/`](../schwerzmann_1989_mito_oxidative_capacity/paper.md), as Hoppeler et al. 1985 only sampled vastus lateralis.)*
2. **Proportional Increase in Sustainable Submaximal Power:**
   * While whole-body $\dot{V}\text{O}_{2\max}/M_b$ increased by $+14\%$ (Table 1: $43.2 \pm 6.3 \to 49.3 \pm 5.7\;\text{mL O}_2\cdot\text{min}^{-1}\cdot\text{kg}^{-1}$) and the $\dot{V}\text{O}_2$ at the $4\;\text{mM}$ blood lactate threshold shifted rightwards by $+7\%$ ($71.9 \pm 7.5\% \to 77.0 \pm 5.7\%$ of $\dot{V}\text{O}_{2\max}$), the maximal constant power maintainable for 30 minutes increased by **$+33\%$** (Fig. 3 & Fig. 4), scaling linearly with *vastus lateralis* mitochondrial volume density ($r = 0.80, P < 0.001$).
   * In our model, increasing `athlete_mito_scale` by $+40\%$ (`1.0 -> 1.40`) at submaximal/threshold power ($230\;\text{W}$) increases maintained muscle freshness and lowers muscle lactate accumulation.
