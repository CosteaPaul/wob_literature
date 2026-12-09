# Thurber & Pontzer et al. (2019) / Pontzer et al. (2016) — Constrained Total Energy Expenditure & Sustained Metabolic Scope Ceiling

* **Authors:** Thurber C, Dugas LR, Ocobock C, Carlson B, Speakman JR, Pontzer H (building on Pontzer H et al., 2016, *Current Biology*, 26(3), 410–417)
* **Year:** 2019
* **Journal:** *Science Advances*, 5(6), eaaw0341
* **DOI:** [10.1126/sciadv.aaw0341](https://doi.org/10.1126/sciadv.aaw0341) (PMID: `31183404`, PMCID: `PMC6551185`)

## Verbatim Abstract

> The limits on maximum sustained energy expenditure are unclear but are of interest because they constrain reproduction, thermoregulation, and physical activity. Here, we show that sustained expenditure in humans, measured as maximum sustained metabolic scope (SusMS), is a function of event duration. We compiled measurements of total energy expenditure (TEE) and basal metabolic rate (BMR) from human endurance events and added new data from adults running ~250 km/week for 20 weeks in a transcontinental race. For events lasting 0.5 to 250+ days, SusMS decreases curvilinearly with event duration, plateauing below 3× BMR. This relationship differs from that of shorter events (e.g., marathons). Incorporating data from overfeeding studies, we find evidence for an alimentary energy supply limit in humans of ~2.5× BMR; greater expenditure requires drawing down the body's energy stores. Transcontinental race data suggest that humans can partially reduce TEE during long events to extend endurance.

## Why This Paper Is Here: Systemic Metabolic Budget (`SusMS_ceiling`), Constrained TEE Compensation, and Overtraining Dynamics

Together with Pontzer et al. (2016, *Current Biology*, `PMC4803033`, $n = 332$ doubly labeled water measurements), Thurber & Pontzer et al. (2019) establish the fundamental whole-body energetic boundary conditions in `models/adaptation.ant`:

1. **Baseline Habitual Metabolic Scope (`1.60× BMR`):**
   * Across global human cohorts ($n = 130$ cohorts in Fig. 1C and $n = 332$ adults in Pontzer et al. 2016), normal daily life (basal metabolic rate + thermic effect of food + habitual non-exercise activity) requires $\sim 1.60\text{–}1.76\times\;\text{BMR}$.
2. **Alimentary / Multi-Week Sustained Metabolic Scope Ceiling (`SusMS_ceiling = 2.50× BMR`):**
   * Across multi-week endurance events and overfeeding studies, maximum sustainable energy intake and expenditure without catabolizing body tissue converges on **`2.50× BMR`** ($2.36 \pm 0.59\times\;\text{BMR}$ intake limit; $2.50\times\;\text{BMR}$ multi-week asymptote in Fig. 1B), expanding up to $\sim 2.9\text{–}3.1\times\;\text{BMR}$ in chronically adapted elite endurance athletes (`VO2_max_scale = 1.45`, `V_mito = 1.65`).
3. **Constrained TEE Compensation (`Metabolic_Compensation ~ 0.30× BMR`):**
   * In the 20-week Race Across the USA (`RAUSA`), doubly labeled water showed that athletes compensated for extreme running workloads by reducing non-exercise expenditure by **$596\;\text{kcal/day}$** (range $400\text{–}923\;\text{kcal/day}$, or $\sim 0.32\times\;\text{BMR}$), lowering their metabolic scope from $3.76\times\;\text{BMR}$ in Week 1 to $2.81\times\;\text{BMR}$ by Week 20.
4. **Why Elite Athletes (`Pogačar`) Sustain 20-Hour Training Weeks While Untrained Athletes Overtrain (`E_aero_repair`):**
   * At the same absolute workload (e.g., $20\;\text{h/wk}$ cycling at $\sim 260\;\text{W}$), an elite athlete operates at a low fraction of their local `AerobicCapacity` (`Slow`-fiber dominant, minimal homeostatic perturbation `E_aero_repair`), keeping their total daily demand (`2.28× BMR`) well below their `SusMS_ceiling` (`2.89× BMR`) with `Systemic_Adaptation_Eff = 1.00`.
   * An untrained/recreational athlete attempting that same workload incurs a massive post-exercise homeostatic & structural repair tax (`E_aero_repair`), pushing their demand (`3.22× BMR`) above their `2.50× BMR` ceiling, accumulating `Overtraining_load`, suppressing anabolic adaptation (`Systemic_Adaptation_Eff < 1.0`), and triggering catabolic regression when pushed further.
