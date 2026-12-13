# Brooks (2018) — The Science and Translation of Lactate Shuttle Theory

* **Authors:** Brooks GA
* **Year:** 2018
* **Journal:** *Cell Metabolism*, 27(4), 757–785
* **DOI:** [10.1016/j.cmet.2018.03.008](https://doi.org/10.1016/j.cmet.2018.03.008) (PMID: `29617642`)

## Verbatim Abstract

> Once thought to be a waste product of anaerobic metabolism, lactate is now known to form continuously under aerobic conditions. Shuttling between producer and consumer cells fulfills at least three purposes for lactate: (1) a major energy source, (2) the major gluconeogenic precursor, and (3) a signaling molecule. "Lactate shuttle" (LS) concepts describe the roles of lactate in delivery of oxidative and gluconeogenic substrates as well as in cell signaling. In medicine, it has long been recognized that the elevation of blood lactate correlates with illness or injury severity. However, with lactate shuttle theory in mind, some clinicians are now appreciating lactatemia as a "strain" and not a "stress" biomarker. In fact, clinical studies are utilizing lactate to treat pro-inflammatory conditions and to deliver optimal fuel for working muscles in sports medicine. The above, as well as historic and recent studies of lactate metabolism and shuttling, are discussed in the following review.

## Key Details Used in Our Model

1. **Intracellular & Fiber-to-Fiber Lactate Shuttle (`M_Vmax_mct4_fast`, `M_Vmax_mct1_slow`, `M_Slow_k_lac_ox`):**
   * Glycolytic Type II (Fast) fibers predominantly express high-capacity **MCT4** (`M_Vmax_mct4_fast = 15.4 mmol/L/min`) to extrude lactate into the interstitium, whereas oxidative Type I (Slow) fibers express high-affinity **MCT1** (`M_Vmax_mct1_slow = 8.8 mmol/L/min`) and mitochondrial lactate oxidation complexes (`k_lac_ox = 0.25`) to take up and oxidize lactate locally (`M_Vmax_mct4_fast > M_Vmax_mct1_slow`).
2. **Systemic Cell-to-Cell Lactate Shuttle (`k_mct4`, `k_mct1`, `H_k_clear`):**
   * Working skeletal muscles export net lactate into the systemic circulation (`k_mct4 = 0.25 min^-1`), where the heart and oxidative consumer tissues import (`k_mct1 = 0.35 min^-1`) and oxidize it (`H_k_clear = 0.30 min^-1`) as a primary aerobic fuel.
