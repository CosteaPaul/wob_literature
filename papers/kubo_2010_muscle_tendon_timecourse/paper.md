# Kubo et al. (2010) — Time Course of Muscle vs. Tendon Adaptation During Training and Detraining

* **Authors:** Kubo K, Ikebukuro T, Yata H, Tsunoda N, Kanehisa H
* **Year:** 2010
* **Journal:** *Journal of Strength and Conditioning Research*, 24(2), 322–331
* **DOI:** [10.1519/jsc.0b013e3181c865e2](https://doi.org/10.1519/jsc.0b013e3181c865e2) (PMID: `19996769`)

## Verbatim Abstract

> The purpose of this study was to investigate the time course of changes in mechanical and morphological properties of muscle and tendon during isometric training and detraining. Eight subjects completed 3 months of isometric knee extension training and detraining for another 3 months. At beginning and on every 1 month of training and detraining periods, muscle strength, neural activation level, muscle and tendon cross-sectional areas (CSA), and tendon stiffness were measured. Training increased muscle strength and neural activation level by 29.6 and 7.3% after 2 months and by 40.5 and 8.9% after 3 months (all p's < 0.05). Muscle CSA and tendon stiffness did not change until 2 months of training period, and afterward, the increases in muscle CSA and tendon stiffness reached statistical significance at the end of training period (both p's < 0.05). During detraining period, muscle strength and neural activation level did not change, although muscle CSA and tendon stiffness decreased to pre-training level at 1 and 2 months of detraining, respectively. These results suggest that the adaptations of tendon properties and muscle morphology to resistance training are slower than those of muscle function and inversely that the adaptations of former to detraining are faster than those of latter.

## Why This Paper Is Here: Muscle–Tendon Remodeling Lag & Detraining Asymmetry

Kubo et al. (2010) directly quantify the **timescale mismatch** between neuromuscular strength, muscle CSA, and tendon stiffness across 3 months of isometric knee-extension training followed by 3 months of detraining ($n = 8$):

1. **Fast neuromuscular gain vs. delayed tendon remodeling:**
   * Knee-extensor strength (`+29.6%` at 2 mo, `+40.5%` at 3 mo) and neural activation (`+7.3%` at 2 mo, `+8.9%` at 3 mo) rise rapidly.
   * Tendon stiffness shows **no significant change through 2 months**, reaching statistical significance only at **3 months** — creating a transient **muscle-to-tendon load imbalance** during months 1–2 where muscle force outpaces tendon tolerance.
2. **Asymmetric detraining kinetics:**
   * During 3 months of detraining, neural activation and strength remain elevated, whereas muscle CSA returns to baseline by **1 month** and tendon stiffness returns to baseline by **2 months**.
3. **Open Model Discrepancy:**
   * `wob_human_physiology` currently models `muscle.ant`, `heart.ant`, and `bloodstream.ant` (+ `adaptation.ant`), with no `tendon.ant` module or per-segment tendon stiffness / remodeling state (`Tendon_stiffness`).
