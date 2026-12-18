# Carter & Hayes (1977) — Universal Bone Apparent Density–Modulus ($E \propto \rho^3$) & Strength ($\sigma \propto \rho^2$) Scaling Laws

* **Authors:** Carter DR, Hayes WC
* **Year:** 1977
* **Journal:** *The Journal of Bone and Joint Surgery (American Volume)*, 59(7), 954–962
* **DOI:** [10.2106/00004623-197759070-00021](https://doi.org/10.2106/00004623-197759070-00021) (PMID: `561786`)

## Verbatim Abstract

> Compression tests of human and bovine trabecular bone specimens with and without marrow in situ were conducted at strain rates of from 0.001 to 10.0 per second. A porous platen above the specimens allowed the escape of marrow during testing. The presence of marrow increased the strength, modulus, and energy absorption of specimens only at the highest strain rate of 10.0 per second. This enhancement of material properties at the highest strain rate was due primarily to the restricted viscous flow of marrow through the platen rather than the flow through the pores of the trabecular bone. In specimens without marrow, the strength was proportional to the square of the apparent density and the modulus was proportional to the cube of the apparent density. Both strength and modulus were approximately proportional to the strain rate raised to the 0.06 power. These power relationships, which were shown to hold for all bone in the skeleton, allow meaningful predictions of bone tissue strength and stiffness based on in vivo density measurements.

## Why This Paper Is Here: Connecting DXA Bone Density Priors to Acute Bone Microstrain (`bone.ant`)

Carter & Hayes (1977) supply the exact mechanistic bridge from **in vivo bone density ($\rho$ / BMD)** to **acute mechanical strain ($\varepsilon = \sigma / E$)** and fracture risk:

1. **Modulus scales with the cube of apparent density ($E \propto \rho^{3.0}$):**
   * A `-10%` drop in bone mineral density (e.g., normal inter-individual SD or aging) reduces elastic modulus by `~27%`, which increases acute cyclic microstrain $\varepsilon$ by **`+37%`** at the same mechanical load — and via Pattin's $\varepsilon^{5.8}$ law, increases microdamage per cycle by **`~6.2×`**!
2. **Ultimate strength scales with the square of apparent density ($\sigma_{\text{ult}} \propto \rho^{2.0}$).**
3. **Weak viscoelastic strain-rate dependence ($\dot{\varepsilon}^{0.06}$).**
4. **Open Model Discrepancy:** `wob_human_physiology` does not yet include `bone.ant` implementing these density-to-modulus and density-to-strength laws.
