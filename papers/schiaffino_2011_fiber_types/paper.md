# Schiaffino & Reggiani (2011) — Mammalian Skeletal Muscle Fiber Types

* **Authors:** Schiaffino S, Reggiani C
* **Year:** 2011
* **Journal:** *Physiological Reviews*, 91(4), 1447–1531
* **DOI:** [10.1152/physrev.00031.2010](https://doi.org/10.1152/physrev.00031.2010) (PMID: `22013216`)

## Verbatim Abstract

> Mammalian skeletal muscle comprises different fiber types, whose identity is first established during embryonic development by intrinsic myogenic control mechanisms and is later modulated by neural and hormonal factors. The relative proportion of the different fiber types varies strikingly between species, and in humans shows significant variability between individuals. Myosin heavy chain isoforms, whose complete inventory and expression pattern are now available, provide a useful marker for fiber types, both for the four major forms present in trunk and limb muscles and the minor forms present in head and neck muscles. However, muscle fiber diversity involves all functional muscle cell compartments, including membrane excitation, excitation-contraction coupling, contractile machinery, cytoskeleton scaffold, and energy supply systems. Variations within each compartment are limited by the need of matching fiber type properties between different compartments. Nerve activity is a major control mechanism of the fiber type profile, and multiple signaling pathways are implicated in activity-dependent changes of muscle fibers. The characterization of these pathways is raising increasing interest in clinical medicine, given the potentially beneficial effects of muscle fiber type switching in the prevention and treatment of metabolic diseases.

## Key Details Used in Our Model

1. **Mitochondrial Volume Density Ratio (`Slow_N_mito` vs. `Fast_N_mito`):**
   * Human Type I (Slow oxidative) fibers have $\sim 6\text{–}8\%$ mitochondrial volume density compared to $\sim 2\text{–}2.5\%$ in Type II (Fast) fibers—a **$3.0 \pm 0.5\times$** mitochondrial ratio (`M_Slow_N_mito / M_Fast_N_mito`).
2. **Troponin C $\text{Ca}^{2+}$ Affinity (`K_Ca`):**
   * Half-maximal myofibrillar $\text{Ca}^{2+}$ activation occurs around $p\text{Ca}_{50} \approx 5.7\text{–}6.0$ ($[\text{Ca}^{2+}]_{50} \approx 1\text{–}3\;\mu\text{M} = 0.001\text{–}0.003\;\text{mM}$, modeled as `K_Ca = 0.002 mM`).
3. **Human Limb & Trunk Fiber Proportions (`alpha_slow`):**
   * Human *vastus lateralis* (`M_legs_alpha_slow`) averages $\sim 50 \pm 6\%$ Type I fibers.
   * Human upper-back / shoulder extensors (`M_upper_back_alpha_slow`) average $\sim 52\text{–}58\%$ Type I fibers.
   * Human elbow flexors / *biceps brachii* (`M_arms_alpha_slow`) are more fast-twitch skewed at $\sim 42 \pm 5\%$ Type I fibers.
