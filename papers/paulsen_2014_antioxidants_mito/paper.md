# Paulsen et al. (2014) — Vitamin C and E Supplementation Hampers Cellular Adaptation to Endurance Training in Humans

* **Authors:** Paulsen G, Cumming KT, Holden G, Hallén J, Rønnestad BR, Sveen O, Skaug A, Paur I, Bastani NE, Østgaard HN, Buer C, Midttun M, Freuchen F, Wiig H, Ulseth ET, Garthe I, Blomhoff R, Benestad HB, Raastad T
* **Year:** 2014
* **Journal:** *The Journal of Physiology*, 592(8), 1887–1901
* **DOI:** [10.1113/jphysiol.2013.267419](https://doi.org/10.1113/jphysiol.2013.267419) (PMID: `24492839`; PMCID: `PMC4001759`)

## Verbatim Abstract

> In this double-blind, randomised, controlled trial, we investigated the effects of vitamin C and E supplementation on endurance training adaptations in humans. Fifty-four young men and women were randomly allocated to receive either 1000 mg of vitamin C and 235 mg of vitamin E or a placebo daily for 11 weeks. During supplementation, the participants completed an endurance training programme consisting of three to four sessions per week (primarily of running), divided into high-intensity interval sessions [4-6 × 4-6 min; >90% of maximal heart rate (HRmax)] and steady state continuous sessions (30-60 min; 70-90% of HRmax). Maximal oxygen uptake (VO2 max), submaximal running and a 20 m shuttle run test were assessed and blood samples and muscle biopsies were collected, before and after the intervention. Participants in the vitamin C and E group increased their VO2 max (mean ± s.d.: 8 ± 5%) and performance in the 20 m shuttle test (10 ± 11%) to the same degree as those in the placebo group (mean ± s.d.: 8 ± 5% and 14 ± 17%, respectively). However, the mitochondrial marker cytochrome c oxidase subunit IV (COX4) and cytosolic peroxisome proliferator-activated receptor-γ coactivator 1 α (PGC-1α) increased in the m. vastus lateralis in the placebo group by 59 ± 97% and 19 ± 51%, respectively, but not in the vitamin C and E group (COX4: -13 ± 54%; PGC-1α: -13 ± 29%; P ≤ 0.03, between groups). Furthermore, mRNA levels of CDC42 and mitogen-activated protein kinase 1 (MAPK1) in the trained muscle were lower in the vitamin C and E group than in the placebo group (P ≤ 0.05). Daily vitamin C and E supplementation attenuated increases in markers of mitochondrial biogenesis following endurance training. However, no clear interactions were detected for improvements in VO2 max and running performance. Consequently, vitamin C and E supplementation hampered cellular adaptations in the exercised muscles, and although this did not translate to the performance tests applied in this study, we advocate caution when considering antioxidant supplementation combined with endurance exercise.

## Key Quantitative Findings (Verified from Abstract)

* **Cohort (PMC4001759):** $N = 54$ completed ($n = 27$ per group: 14 women, 13 men each; 40 recreationally endurance-trained, 14 untrained; baseline $\dot{V}\text{O}_{2\max} = 53 \pm 9$ in Vit C+E vs $53 \pm 8\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$ in Placebo), 11 weeks endurance training (3–4 sessions/wk: HIIT 4–6×4–6 min >90% HRmax + continuous 30–60 min 70–90% HRmax) with daily **1000 mg Vitamin C + 235 mg Vitamin E** vs. **Placebo**.
* **Oxidative stress (plasma 8-iso-PGF2α):** Rose in Placebo ($74 \pm 33 \to 88.2 \pm 29\;\text{pg/mL}$, $P = 0.03$) but not in Vit C+E ($87.1 \to 85.5\;\text{pg/mL}$).
* **$\dot{V}\text{O}_{2\max}$:** Placebo **$+8 \pm 5\%$** vs. Vit C+E **$+8 \pm 5\%$** (identical!).
* **20-m shuttle run:** Placebo $+14 \pm 17\%$ vs. Vit C+E $+10 \pm 11\%$.
* **Mitochondrial biogenesis (`COX4`):** Placebo **$+59 \pm 97\%$** vs. Vit C+E **$-13 \pm 54\%$** ($P \le 0.03$).
* **PGC-1α protein:** Placebo **$+19 \pm 51\%$** vs. Vit C+E **$-13 \pm 29\%$** ($P \le 0.03$).

## Why This Paper Challenges the Current Adaptation Model

`models/adaptation.ant` currently treats ROS **only** as severe-domain oxidative damage (`ros_excess` $\to$ `Q_mito` impairment) and has **no hormetic ROS co-activation term in `S_AMPK`** nor an exogenous antioxidant scavenging input (`antioxidant_supp`). As a result, scavenging ROS currently predicts zero blunting of mitochondrial biogenesis (`V_mito`)!
