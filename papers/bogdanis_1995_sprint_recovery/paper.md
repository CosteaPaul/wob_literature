# Bogdanis et al. (1995) — 30s Sprint Metabolite Depletion & Recovery Kinetics

* **Authors:** Bogdanis GC, Nevill ME, Boobis LH, Lakomy HK, Nevill AM
* **Year:** 1995
* **Journal:** *The Journal of Physiology*, 482(2), 467–480
* **DOI:** [10.1113/jphysiol.1995.sp020533](https://doi.org/10.1113/jphysiol.1995.sp020533) (PMID: `7714837`)

## Verbatim Abstract

> 1. The recovery of power output and muscle metabolites was examined following maximal sprint cycling exercise. Fourteen male subjects performed two 30 s cycle ergometer sprints separated by 1.5, 3 and 6 min of recovery, on three separate occasions. On a fourth occasion eight of the subjects performed only one 30 s sprint and muscle biopsies were obtained during recovery.
> 2. At the end of the 30 s sprint phosphocreatine (PCr) and ATP contents were 19.7 +/- 1.2 and 70.5 +/- 6.5% of the resting values (rest), respectively, while muscle lactate was 119.0 +/- 4.6 mmol (kg dry wt)-1 and muscle pH was 6.72 +/- 0.06. During recovery, PCr increased rapidly to 65.0 +/- 2.8% of rest after 1.5 min, but reached only 85.5 +/- 3.5% of rest after 6 min of recovery. At the same time ATP and muscle pH remained low (19.5 +/- 0.9 mmol (kg dry wt)-1 and 6.79 +/- 0.02, respectively). Modelling of the individual PCr resynthesis using a power function curve gave an average half-time for PCr resynthesis of 56.6 +/- 7.3 s.
> 3. Recovery of peak power output (PPO), peak pedal speed (maxSp) and mean power during the initial 6 s (MPO6) of sprint 2 did not reach the control values after 6 min of rest, and occurred in parallel with the resynthesis of PCr, despite the low muscle pH. High correlations (r = 0.71-0.86; P < 0.05) were found between the percentage resynthesis of PCr and the percentage restoration of PPO, maxSp and MPO6 after 1.5 and 3 min of recovery. No relationship was observed between muscle pH recovery and power output restoration during sprint 2 (P > 0.05).
> 4. These data suggest that PCr resynthesis after 30 s of maximal sprint exercise is slower than previously observed after dynamic exercise of longer duration, and PCr resynthesis is important for the recovery of power during repeated bouts of sprint exercise.

## Key Details Used in Our Model

1. **Mitochondrial Unit Oxidative Turnover (`v_mito_unit`) & Sprint PCr Resynthesis:**
   * Following a 30–45s maximal sprint, $[\text{PCr}]$ resynthesizes with a half-time $t_{1/2} = 56.6 \pm 7.3\;\text{s}$, recovering from $19.7 \pm 1.2\%$ of rest at the end of the sprint to $65.0 \pm 2.8\%$ of rest after $1.5\;\text{min}$ ($90\;\text{s}$) of recovery.
   * This directly constrains `v_mito_unit = 10.5 mM/min` in `MuscleCell`.
2. **Glycolytic Flux (`V_gly_max`, `Km_ADP_gly`, `Ki_lac_gly`) & Fatigue Inhibition Thresholds (`Ki_Pi`, `Ki_H`):**
   * End-sprint intracellular lactate reaches $119.0 \pm 4.6\;\text{mmol/kg dry wt}$ ($\approx 25\text{–}30\;\text{mM}$ in cell water), inhibiting PFK (`Ki_lac_gly = 26.0 mM`) and reducing cross-bridge force alongside accumulated $[\text{P}_i]$ (`Ki_Pi = 13.5 mM`, `Ki_H = 9.0 mM`).
