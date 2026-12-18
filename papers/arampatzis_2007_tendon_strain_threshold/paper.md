# Arampatzis et al. (2007) — Cyclic Strain-Magnitude Threshold for Human Achilles Tendon Adaptation

* **Authors:** Arampatzis A, Karamanidis K, Albracht K
* **Year:** 2007
* **Journal:** *Journal of Experimental Biology*, 210(Pt 15), 2743–2753
* **DOI:** [10.1242/jeb.003814](https://doi.org/10.1242/jeb.003814) (PMID: `17644689`)

## Verbatim Abstract

> Tendons are able to remodel their mechanical and morphological properties in response to mechanical loading. However, there is little information about the effects of controlled modulation in cyclic strain magnitude applied to the tendon on the adaptation of tendon's properties in vivo. The present study investigated whether the magnitude of the mechanical load induced as cyclic strain applied to the Achilles tendon may have a threshold in order to trigger adaptation effects on tendon mechanical and morphological properties. Twenty-one adults (experimental group, N=11; control group, N=10) participated in the study. The participants of the experimental group exercised one leg at low-magnitude tendon strain (2.85+/-0.99%) and the other leg at high-magnitude tendon strain (4.55+/-1.38%) of similar frequency and volume. After 14 weeks of exercise intervention we found a decrease in strain at a given tendon force, an increase in tendon-aponeurosis stiffness and tendon elastic modulus and a region-specific hypertrophy of the Achilles tendon only in the leg exercised at high strain magnitude. These findings provide evidence of the existence of a threshold or set-point at the applied strain magnitude at which the transduction of the mechanical stimulus may influence the tensional homeostasis of the tendons. The results further show that the mechanical load exerted on the Achilles tendon during the low-strain-magnitude exercise is not a sufficient stimulus for triggering further adaptation effects on the Achilles tendon than the stimulus provided by the mechanical load applied during daily activities.

## Why This Paper Is Here: Mechanical Strain Threshold for Tendon Remodeling

Arampatzis, Karamanidis, and Albracht (2007) use a within-subject 14-week contralateral design ($N = 11$ experimental, $N = 10$ control) matching frequency and total loading volume across legs while varying only **cyclic strain magnitude**:

1. **Low-strain leg (`2.85 ± 0.99%` strain):** Produces **no** increase in tendon-aponeurosis stiffness, elastic modulus, or CSA above habitual daily activity.
2. **High-strain leg (`4.55 ± 1.38%` strain):** Significantly increases tendon stiffness, Young's modulus, and region-specific CSA, reducing strain at a given tendon force.
3. **Mechanistic consequence for `tendon.ant`:** Tendon remodeling requires crossing a **mechanotransduction strain set-point** (~4.0–4.5% tendon strain, corresponding to high-force loading ~85–90% MVC); low-force, high-volume cyclic loading alone does not stiffen or hypertrophy the tendon.
4. **Open Model Discrepancy:** `wob_human_physiology` does not yet include `tendon.ant` or a strain-thresholded tendon remodeling law (`Tendon_stiffness`, `Tendon_strain_threshold`).
