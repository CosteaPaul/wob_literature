# Schwerzmann et al. (1989) — Cross-Muscle Invariance of Intrinsic Mitochondrial Oxidative Capacity

* **Authors:** Schwerzmann K, Hoppeler H, Kayar SR, Weibel ER
* **Year:** 1989
* **Journal:** *Proceedings of the National Academy of Sciences of the United States of America (PNAS)*, 86(5), 1583–1587
* **DOI:** [10.1073/pnas.86.5.1583](https://doi.org/10.1073/pnas.86.5.1583) (PMID: `2922400`, PMCID: `PMC286742`)

## Verbatim Abstract

> The oxidative capacity of cat skeletal muscles (soleus, gracilis, and gracilis chronically stimulated for 28 days) was derived from the total mitochondrial content in the muscle, the surface area of mitochondrial inner membranes, and respiratory activities of isolated mitochondria. Mitochondrial content was estimated by standard morphometry. The surface area of mitochondrial inner membranes per unit volume of mitochondria was estimated by a stereological method. The respiratory activities of isolated mitochondria were measured biochemically, using pyruvate/malate, glutamate/malate, succinate, or cytochrome c as substrate. Structurally and functionally, mitochondria from the three muscle types showed nearly identical characteristics. Oxidative activity was dependent on substrate; with succinate, 5.8 ml of O2 per min per ml of mitochondria was the rate most likely to represent physiological conditions. Oxidative activities of 3.1 ml.min-1.ml-1 with pyruvate/malate and 14.5 ml.min-1.ml-1 with cytochrome c as substrates were theoretical lower and upper bounds. The oxidative capacity of each of the three muscles was thus in direct proportion to the total volume of mitochondria in the muscle. The respiratory capacity of isolated mitochondria was very near to the maximal oxygen uptake rate of mitochondria that is commonly estimated in intact muscles of a wide variety of animals.

## Why This Paper Is Here: Cross-Muscle Invariance of Intrinsic Mitochondrial Kinetics

Schwerzmann, Hoppeler, Kayar, and Weibel (1989) directly tested whether mitochondria isolated from distinct skeletal muscles with vastly different fiber types and oxidative demands — slow-twitch oxidative **soleus**, fast-twitch glycolytic **gracilis**, and **chronically stimulated gracilis** (whose mitochondrial volume density increased nearly 3-fold) — differ in their intrinsic structure or specific respiratory capacity per unit of mitochondrial volume:

1. **Cross-Muscle & Cross-Fiber-Type Invariance of Intrinsic Mitochondrial Kinetics (`v_mito_unit`, `Km_ADP`, `Km_Pi`):**
   * **Finding:** *"Structurally and functionally, mitochondria from the three muscle types showed nearly identical characteristics... The oxidative capacity of each of the three muscles was thus in direct proportion to the total volume of mitochondria in the muscle."*
   * Inner mitochondrial membrane surface density per unit mitochondrial volume and State 3 oxidative phosphorylation rates per $\text{mL}$ of mitochondria ($3.1\;\text{mL O}_2\cdot\text{min}^{-1}\cdot\text{mL}^{-1}$ with pyruvate/malate; $5.8\;\text{mL O}_2\cdot\text{min}^{-1}\cdot\text{mL}^{-1}$ with succinate, corresponding to $\sim 10.5\;\text{mM ATP}\cdot\text{min}^{-1}$ per normalized mitochondrial volume unit in cytoplasmic water) were invariant across slow, fast, and endurance-adapted muscles.
   * **Model Architectural Rule:** In `models/muscle.ant` and `models/main.ant`, the intrinsic mitochondrial unit constants (`v_mito_unit`, `Km_ADP`, `Km_Pi`) are **strictly invariant (`max_spread == 0.0`)** across all 10 fiber pools (`Slow` and `Fast` pools of `M`, `M_legs`, `M_lower_back`, `M_upper_back`, and `M_arms`), while whole-muscle and fiber-pool oxidative capacity scales linearly with mitochondrial volume density (`N_mito`).
