# Jones et al. (2008) — $^{31}\text{P}$-MRS Metabolic Bifurcation Below vs. Above Critical Power

* **Authors:** Jones AM, Wilkerson DP, DiMenna F, Fulford J, Poole DC
* **Year:** 2008
* **Journal:** *American journal of physiology. Regulatory, integrative and comparative physiology*, 294(2), R585-93
* **DOI:** [10.1152/ajpregu.00731.2007](https://doi.org/10.1152/ajpregu.00731.2007) (PMID: `18056980`)

## Verbatim Abstract

> We tested the hypothesis that the asymptote of the hyperbolic relationship between work rate and time to exhaustion during muscular exercise, the "critical power" (CP), represents the highest constant work rate that can be sustained without a progressive loss of homeostasis [as assessed using (31)P magnetic resonance spectroscopy (MRS) measurements of muscle metabolites]. Six healthy male subjects initially completed single-leg knee-extension exercise at three to four different constant work rates to the limit of tolerance (range 3-18 min) for estimation of the CP (mean +/- SD, 20 +/- 2 W). Subsequently, the subjects exercised at work rates 10% below CP (<CP) for 20 min and 10% above CP (>CP) for as long as possible, while the metabolic responses in the contracting quadriceps muscle, i.e., phosphorylcreatine concentration ([PCr]), P(i) concentration ([P(i)]), and pH, were estimated using (31)P-MRS. All subjects completed 20 min of <CP exercise without duress, whereas the limit of tolerance during >CP exercise was 14.7 +/- 7.1 min. During <CP exercise, stable values for [PCr], [P(i)], and pH were attained within 3 min after the onset of exercise, and there were no further significant changes in these variables (end-exercise values = 68 +/- 11% of baseline [PCr], 314 +/- 216% of baseline [P(i)], and pH 7.01 +/- 0.03). During >CP exercise, however, [PCr] continued to fall to the point of exhaustion and [P(i)] and pH changed precipitously to values that are typically observed at the termination of high-intensity exhaustive exercise (end-exercise values = 26 +/- 16% of baseline [PCr], 564 +/- 167% of baseline [P(i)], and pH 6.87 +/- 0.10, all P < 0.05 vs. <CP exercise). These data support the hypothesis that the CP represents the highest constant work rate that can be sustained without a progressive depletion of muscle high-energy phosphates and a rapid accumulation of metabolites (i.e., H(+) concentration and [P(i)]), which have been associated with the fatigue process.

## Key Details Used in Our Model

The replay uses the leg power yielding 10 mM intracellular lactate at 15 min as a CP proxy, not a measured CP. It brackets that crossing over the segment's mechanical range instead of clipping to 80–130 W.

1. **Emergent Homeostatic Bifurcation Around Critical Power (`0.90 * CP` vs. `1.10 * CP`):**
   * At $10\%$ below $\text{CP}$, $[\text{PCr}]$ and $[\text{P}_i]$ attain a true steady state within $3\;\text{min}$ ($[\text{P}_i] \approx 314 \pm 216\%$ of baseline) with minimal drift through $20\;\text{min}$.
   * At $10\%$ above $\text{CP}$, $[\text{PCr}]$ continues falling to $26 \pm 16\%$ of baseline and $[\text{P}_i]$ surges above $500\%$ of baseline by $\sim 15\;\text{min}$ without any explicit threshold switch in `muscle.ant`.
