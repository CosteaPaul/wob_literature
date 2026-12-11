# Yeo et al. (2008) — Skeletal Muscle Adaptation and Performance Responses to Once a Day Versus Twice Every Second Day Endurance Training Regimens

* **Authors:** Yeo WK, Paton CD, Garnham AP, Burke LM, Carey AL, Hawley JA
* **Year:** 2008
* **Journal:** *Journal of Applied Physiology*, 105(5), 1462–1470
* **DOI:** [10.1152/japplphysiol.90882.2008](https://doi.org/10.1152/japplphysiol.90882.2008) (PMID: `18772325`)

## Verbatim Abstract

> We determined the effects of a cycle training program in which selected sessions were performed with low muscle glycogen content on training capacity and subsequent endurance performance, whole body substrate oxidation during submaximal exercise, and several mitochondrial enzymes and signaling proteins with putative roles in promoting training adaptation. Seven endurance-trained cyclists/triathletes trained daily (High) alternating between 100-min steady-state aerobic rides (AT) one day, followed by a high-intensity interval training session (HIT; 8 x 5 min at maximum self-selected effort) the next day. Another seven subjects trained twice every second day (Low), first undertaking AT, then 1-2 h later, the HIT. These training schedules were maintained for 3 wk. Forty-eight hours before and after the first and last training sessions, all subjects completed a 60-min steady-state ride (60SS) followed by a 60-min performance trial. Muscle biopsies were taken before and after 60SS, and rates of substrate oxidation were determined throughout this ride. Resting muscle glycogen concentration (412 +/- 51 vs. 577 +/- 34 micromol/g dry wt), rates of whole body fat oxidation during 60SS (1,261 +/- 247 vs. 1,698 +/- 174 micromol.kg(-1).60 min(-1)), the maximal activities of citrate synthase (45 +/- 2 vs. 54 +/- 1 mmol.kg dry wt(-1).min(-1)), and beta-hydroxyacyl-CoA-dehydrogenase (18 +/- 2 vs. 23 +/- 2 mmol.kg dry wt(-1).min(-1)) along with the total protein content of cytochrome c oxidase subunit IV were increased only in Low (all P < 0.05). Mitochondrial DNA content and peroxisome proliferator-activated receptor-gamma coactivator-1alpha protein levels were unchanged in both groups after training. Cycling performance improved by approximately 10% in both Low and High. We conclude that compared with training daily, training twice every second day compromised high-intensity training capacity. While selected markers of training adaptation were enhanced with twice a day training, the performance of a 1-h time trial undertaken after a 60-min steady-state ride was similar after once daily or twice every second day training programs.

## Key Quantitative Findings (Verified from Abstract)

* **Cohort:** $N = 14$ endurance-trained cyclists/triathletes ($n = 7$ `High` once-daily vs. $n = 7$ `Low` twice-every-second-day, 3 weeks).
* **Mitochondrial enzymes (increased *only* in `Low`, $P < 0.05$):**
  * Citrate synthase (`CS`): $45 \pm 2 \to 54 \pm 1\;\text{mmol}\cdot\text{kg dw}^{-1}\cdot\text{min}^{-1}$ (**+20%**, `1.20x`).
  * $\beta$-HAD: $18 \pm 2 \to 23 \pm 2\;\text{mmol}\cdot\text{kg dw}^{-1}\cdot\text{min}^{-1}$ (**+28%**, `1.28x`).
  * COX4 protein & whole-body fat oxidation also increased only in `Low`.
* **1-h Time-Trial Performance:** Improved by **~10% in BOTH `Low` and `High`**.

## Why This Paper Challenges the Current Adaptation Model

In `models/adaptation.ant`, low `Glycogen` currently feeds **only** into punitive `Overtraining_load` (`k_glyc_ot * (1 - Glycogen)^3`) and has **no positive AMPK glycogen-binding-subunit signaling boost** (`S_AMPK`). Consequently, lowering `k_glyc_refill` (Train-Low) currently predicts *lower* `Vv_mito` than Train-High — the exact opposite of Yeo et al. (2008)!
