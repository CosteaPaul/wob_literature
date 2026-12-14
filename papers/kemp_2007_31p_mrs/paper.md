# Kemp, Meyerspeer, & Moser (2007) — Quantitative $^{31}\text{P}$-MRS Review

* **Authors:** Kemp GJ, Meyerspeer M, Moser E
* **Year:** 2007
* **Journal:** *NMR in Biomedicine*, 20(6), 555–565
* **DOI:** [10.1002/nbm.1192](https://doi.org/10.1002/nbm.1192) (PMID: `17628042`)

## Verbatim Abstract

> 31P MRS offers a unique view of muscle metabolism in vivo, but correct quantification is important. Inter-study correlation of estimates of [Pi] and [phosphocreatine (PCr)] in a number of published studies suggest that the main technical problem in calibrated 31P MRS studies is the measurement of PCr and Pi signal intensities, rather than absolute quantification of [ATP]. For comparison, we discuss the few published biopsy studies of calf muscle and a selection of the many studies of quadriceps muscle. The ATP concentration is close to the value that we obtained in calf muscle in our own study, presented here, on four healthy subjects, by localised 31P MRS using a surface coil incorporating an internal reference and calibrated using an external phantom. However, the freeze-clamp biopsy PCr concentration is approximately 20% lower than the value obtained by 31P MRS, consistent with PCr breakdown by creatine kinase during freezing. Finally, we illustrate some consequences of uncertainty in resting [PCr] for analysis of mitochondrial function from PCr kinetics using a published 31P MRS study of exercise and recovery: the lower the assumed resting [PCr], the lower the absolute rate of oxidative ATP synthesis estimated from the PCr resynthesis rate; in addition, the lower the assumed resting [PCr], or the higher the assumed [total creatine], the higher the apparent resting [ADP], and therefore the more sigmoid the relationship between the rate of oxidative ATP synthesis and [ADP]. Correct quantification of resting metabolite concentrations is crucially important for this sort of analysis. Our own results ([PCr] = 33 +/- 2 mM, [Pi] = 4.5 +/- 0.2 mM, and [ATP] = 8.2 +/- 0.4 mM; mean +/- SEM) are close to the overall mean values of the 10 published studies on calf muscle by 'calibrated' 31P MRS (as in the present work), and of [PCr] and [Pi] in a representative selection of 'uncalibrated' 31P MRS studies (i.e. from measured PCr/ATP and Pi/ATP ratios, assuming a literature value for [ATP]).

## Key Details Used in Our Model

The reported PCr and Pi means and SEMs in `numbers.yaml` refer to the
authors' calibrated calf measurements (n=4), not model defaults. The
existing screening intervals are broad modeling ranges, not confidence
intervals for those means. Passing them does not validate the resting
Pi/PCr ratio or establish that calf measurements apply to quadriceps.

1. **Resting Phosphate Concentrations (`models/muscle.ant`):**
   * Cytoplasmic $[\text{ATP}]_0 = 8.2 \pm 0.4\;\text{mM}$ (calibrated across 10 $^{31}\text{P}$-MRS and biopsy studies).
   * Cytoplasmic $[\text{PCr}]_0 \approx 26\;\text{mM}$ in freeze-clamp needle biopsies up to $33 \pm 2\;\text{mM}$ in calibrated $^{31}\text{P}$-MRS, with total creatine $[\text{PCr}] + [\text{Cr}] \approx 38\text{–}42\;\text{mM}$.
   * Cytoplasmic $[\text{P}_i]_0 \approx 2.0\text{–}4.5\;\text{mM}$ (`Pi_rest`), and free $[\text{ADP}]_0 \approx 10\text{–}25\;\mu\text{M}$ (`0.015 mM`).
2. **Mitochondrial Affinity Constants (`Km_ADP`, `Km_Pi`):**
   * Oxidative phosphorylation is half-saturated at $[\text{ADP}] \approx 20\text{–}35\;\mu\text{M}$ (`Km_ADP = 0.025 mM`) and $[\text{P}_i] \approx 1.5\text{–}3.5\;\text{mM}$ (`Km_Pi = 2.5 mM`).
3. **Creatine Kinase Equilibrium Buffering (`k_ck_f`, `k_ck_r`):**
   * During submaximal exercise (`180 W`), the near-equilibrium Creatine Kinase reaction ($\text{PCr} + \text{ADP} \leftrightarrow \text{Cr} + \text{ATP}$) buffers cytoplasmic $[\text{ATP}]$ within $\ge 85\%$ of its resting concentration while conserving total intracellular phosphate ($[\text{ATP}] + [\text{ADP}] + [\text{P}_i] + [\text{PCr}]$).
