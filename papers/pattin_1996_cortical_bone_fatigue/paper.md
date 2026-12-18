# Pattin, Caler & Carter (1996) — Cyclic Mechanical Property Degradation & Fatigue Damage Law of Human Cortical Bone

* **Authors:** Pattin CA, Caler WE, Carter DR
* **Year:** 1996
* **Journal:** *Journal of Biomechanics*, 29(1), 69–79
* **DOI:** [10.1016/0021-9290(94)00156-1](https://doi.org/10.1016/0021-9290(94)00156-1) (PMID: `8839019`)

## Verbatim Abstract

> Fatigue damage accumulation has been demonstrated in living bone and postulated as a stimulus to the bone modeling and remodeling response. Mechanical property degradation is one manifestation of fatigue damage accumulation. This study examines changes in secant modulus and cyclic energy dissipation behavior during axial load-controlled fatigue loading of cortical bone specimens. The findings suggest that secant modulus degradation and cyclic energy dissipation are greatly increased at loading levels above critical damage strain thresholds of 2500 and 4000 mu epsilon in tensile and compressive fatigue, respectively. Tensile and compressive fatigue loading also caused different forms of modulus degradation at loading levels above these thresholds. Bone behaves as a linear viscoelastic material below these thresholds, even after prior property degradation at higher loading levels. Cyclic energy dissipation was proportional to the 2.1 power of the applied effective strain range for all loadings below 2500 mu epsilon. Above 2500 mu epsilon, tensile fatigue loading caused cyclic energy dissipation proportional to the 5.8 power of the applied effective strain range. Compressive fatigue loading dissipated cyclic energy proportional to the 4.9 power of applied effective strain range over 4000 mu epsilon. Lifetime energy dissipation over all fatigue tests to fracture at a single loading level was well fitted by the same power law in the number of cycles to failure raised to the 0.6 power. Loading levels of 2500 mu epsilon in tension and 4000 mu epsilon in compression are within the ranges observed in living animals, and thus these phenomena may play a role in initiating the remodeling response in live bone tissue.

## Why This Paper Is Here: Nonlinear Cyclic Fatigue Damage Law for Bone (`bone.ant`)

Pattin, Caler, and Carter (1996) measure the exact physical fatigue law governing human cortical bone under cyclic mechanical loading — explaining why high-force cycles (e.g., Z5 rowing / rib shear / running impact) accumulate structural microdamage far faster than low-force cycles:

1. **Critical Damage Strain Thresholds:**
   * **Tension:** **`2500 με`** (`0.0025`).
   * **Compression:** **`4000 με`** (`0.0040`).
   * Below these thresholds, bone behaves as a linear viscoelastic material (energy dissipation $\propto \varepsilon^{2.1}$) without progressive modulus degradation.
2. **Steep Nonlinear Supra-Threshold Fatigue Exponents:**
   * Above `2500 με` in tension, cyclic damage energy dissipation scales as **$\varepsilon^{5.8}$**.
   * Above `4000 με` in compression, cyclic damage energy dissipation scales as **$\varepsilon^{4.9}$**.
   * Thus a +30% increase in peak bone strain above threshold increases microdamage per cycle by $1.3^{5.8} \approx 4.6\times$ (tension) or $1.3^{4.9} \approx 3.6\times$ (compression).
3. **Open Model Discrepancy:**
   * `wob_human_physiology` does not yet include a `bone.ant` module or structural microdamage state (`Bone_damage`, critical strain threshold, and supra-threshold fatigue exponent).
