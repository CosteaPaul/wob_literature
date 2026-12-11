# Pataky et al. (2025) — Individual-Participant 12-Week HIIT vs. Resistance Training Dataset

* **Authors:** Pataky MW, Heppelmann CJ, Sevits KJ, Asokan AK, Kumar AP, Klaus KA, Dasari S, Kunz HE, Strub MD, Robinson MM, Coon JJ, Lanza IR, Adams CM, Nair KS
* **Year:** 2025
* **Journal:** *Nature Communications*, 16, 4832
* **DOI:** [10.1038/s41467-025-60049-0](https://doi.org/10.1038/s41467-025-60049-0) (PMID: `40419489`, PMCID: `PMC12216477`)

## Verbatim Abstract

> Despite indisputable benefits of different exercise modes, the molecular underpinnings of their divergent responses remain unclear. We investigate post-translational modifications in human skeletal muscle following 12 weeks of high-intensity aerobic interval or resistance exercise training. High-intensity aerobic training induces acetylproteome modifications including several mitochondrial proteins, indicating post-translational regulation of energetics machinery, whereas resistance exercise training regulates phosphoproteomic modifications of contractile/cytoskeletal machinery, consistent with greater strength. Furthermore, despite similar transcriptional responses to a single acute bout of aerobic and resistance exercise, more robust phosphoproteomic and metabolomic responses occur with acute aerobic exercise, including phosphorylation of structural/contractile and membrane transport machinery, and the nascent polypeptide-associated complex-α, a regulator of protein translation. Together, our findings provide new insight on the intricate phosphoproteomic and acetylproteomic modifications in muscle that potentially explain physiological responses to different modes of chronic and acute exercise. This study is registered with ClinicalTrials.gov, numbers NCT01477164 and NCT04158375.

## Verified Full-Text Methods & Results Summary

- **Chronic Training Cohort (NCT01477164; samples originally from Robinson et al. 2017, *Cell Metabolism*):** 14 healthy inactive young adults (age 18–30 yr, BMI 20.0–32.0 kg/m²) randomized to 12 weeks of supervised **HIIT** ($n=7$: 3 F, 4 M) or **RT** ($n=7$: 3 F, 4 M). (A separate acute one-legged exercise cohort, NCT04158375, $n=29$ untrained adults aged 18–55 yr in AAE $n=10$ and ARE $n=19$, is also reported in the paper for acute PTM/transcriptomic/metabolomic responses but is not part of the 12-week training benchmark.)
- **Supervised 12-Week Training Protocols:**
  - **HIIT:** 3 days/week (Mon/Wed/Fri) cycle ergometer intervals ($4 \times 4\text{ min}$ at $>90\%\ \dot{V}\text{O}_{2\text{peak}}$ with 3 min unloaded pedaling recovery) plus 2 days/week (Tue/Thu) inclined motorized treadmill walking (45 min at 2–4 mph, $70\%\ \dot{V}\text{O}_{2\text{peak}}$).
  - **RT:** 4 days/week (60 min/session) supervised progressive lower-body (Mon/Thu) and upper-body (Tue/Fri) weight training.
- **Phenotypic Measurements:** DXA (Lunar) fat-free mass (FFM) and cycle ergometer $\dot{V}\text{O}_{2\text{peak}}$ were measured at baseline and during week 12; two-stage euglycemic insulin clamp was performed 3 days post-exercise; resting vastus lateralis biopsies were collected at 0700 h (high-resolution Oroboros Oxygraph-2K State 3 CI+II mitochondrial respiration on fresh isolated mitochondria) and 1000 h (proteomics/PTMs, RNA-seq, metabolomics, TEM mitochondrial morphology) after 3 days of weighed meals and 72 h post-exercise.
- **Key Chronic Training Results (Fig. 2B & Proteomics):** HIIT significantly increased $\dot{V}\text{O}_{2\text{peak}}$, mitochondrial State 3 respiration, mitochondrial density, global mitochondrial proteome (~9% of >5000 proteins), and mitochondrial lysine acetylation (~22% of acetylpeptides; SIRT3 upregulated). RT significantly increased leg-press 1RM strength, lean mass, and phosphorylation of contractile/cytoskeletal proteins (~7% of >9000 phosphopeptides, e.g., titin, myosin-1, filamin-C, nebulin) with minimal acetylproteome change (~1%). Myofiber cross-sectional area (CSA) is not reported in this paper.

## Why This Paper Is Here: Complete Per-Participant Pre/Post Data (`HIIT 1–7` & `RT 1–7`)

Rather than relying only on population means and standard deviations, Pataky et al. (2025) (building on Robinson et al. 2017, *Cell Metabolism*, NCT01477164) publishes the complete per-participant `Source Data` (`41467_2025_60049_MOESM4_ESM.xlsx`, Sheets `Supp Table S1` and `Figure 2B`) for all **14 young adults** (`HIIT 1–7` and `RT 1–7`) across 12 weeks of supervised training:

| Participant ID | Sex | Age | Height (cm) | Mass (kg) | $\dot{V}\text{O}_{2\text{peak}}$ Pre $\to$ Post ($\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$) | State 3 CI+II Resp Pre $\to$ Post ($\text{pmol O}_2\cdot\text{s}^{-1}\cdot\text{mg}^{-1}$) | 1RM Leg Press Pre $\to$ Post ($\text{lb}/\text{kg leg FFM}$) | Lean Mass Pre $\to$ Post ($\text{kg}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`HIIT 1`** | F | 21.6 | 165.4 | 57.9 | $31.02 \to 35.03$ (`+12.9%`) | $431.6 \to 805.6$ (`+86.7%`) | $12.34 \to 14.11$ (`+14.4%`) | $39.16 \to 38.92$ (`-0.6%`) |
| **`HIIT 2`** | M | 20.4 | 175.3 | 79.2 | $38.86 \to 43.73$ (`+12.5%`) | $495.0 \to 832.7$ (`+68.2%`) | $13.42 \to 14.56$ (`+8.5%`) | $53.48 \to 53.35$ (`-0.2%`) |
| **`HIIT 3`** | F | 20.9 | 166.7 | 73.5 | $29.67 \to 32.52$ (`+9.6%`) | $604.1 \to 617.2$ (`+2.2%`) | $11.11 \to 13.18$ (`+18.6%`) | $41.18 \to 42.43$ (`+3.0%`) |
| **`HIIT 4`** | M | 20.3 | 183.5 | 68.6 | $42.96 \to 53.44$ (`+24.4%`) | $643.9 \to 1025.7$ (`+59.3%`) | $15.85 \to 14.55$ (`-8.2%`) | $54.05 \to 52.99$ (`-2.0%`) |
| **`HIIT 5`** | M | 20.8 | 181.2 | 87.4 | $29.99 \to 43.58$ (`+45.3%`) | — | $17.81 \to 19.69$ (`+10.6%`) | $57.63 \to 59.88$ (`+3.9%`) |
| **`HIIT 6`** | M | 29.0 | 182.3 | 91.2 | $31.49 \to 38.93$ (`+23.6%`) | $718.3 \to 1143.6$ (`+59.2%`) | $20.88 \to 22.71$ (`+8.7%`) | $60.19 \to 59.57$ (`-1.0%`) |
| ~~**`HIIT 7`**~~ ⚠️ | F | 30.0 | 165.4 | 64.3 | $32.77 \to 32.62$ (`-0.5%`) | $716.4 \to 902.5$ (`+26.0%`) | $14.14 \to 22.69$ (`+60.5%`) | $41.02 \to 42.58$ (`+3.8%`) |
| ~~**`RT 1`**~~ ⚠️ | M | 22.6 | 184.5 | 97.8 | $21.12 \to 23.68$ (`+12.1%`) | $207.4 \to 732.1$ (`+253.0%`) | $15.26 \to 17.03$ (`+11.7%`) | $60.34 \to 62.64$ (`+3.8%`) |
| **`RT 2`** | F | 28.0 | 180.8 | 80.7 | $29.29 \to 30.40$ (`+3.8%`) | $390.7 \to 303.2$ (`-22.4%`) | $9.47 \to 15.08$ (`+59.3%`) | $51.07 \to 54.69$ (`+7.1%`) |
| **`RT 3`** | M | 22.9 | 191.7 | 81.8 | $42.92 \to 41.63$ (`-3.0%`) | $441.9 \to 374.4$ (`-15.3%`) | $13.37 \to 17.19$ (`+28.5%`) | $64.11 \to 65.61$ (`+2.3%`) |
| **`RT 4`** | F | 20.5 | 157.0 | 56.0 | $32.00 \to 30.02$ (`-6.2%`) | $479.7 \to 651.2$ (`+35.7%`) | $13.56 \to 19.42$ (`+43.3%`) | $36.40 \to 37.22$ (`+2.2%`) |
| ~~**`RT 5`**~~ ⚠️ | M | 26.0 | 196.9 | 90.4 | $39.95 \to 45.19$ (`+13.1%`) | $495.1 \to 912.6$ (`+84.3%`) | $13.03 \to 15.31$ (`+17.5%`) | $69.24 \to 71.39$ (`+3.1%`) |
| **`RT 6`** | F | 29.0 | 157.1 | 60.0 | $31.05 \to 33.67$ (`+8.4%`) | $555.7 \to 590.6$ (`+6.3%`) | $18.16 \to 23.58$ (`+29.8%`) | $38.26 \to 38.98$ (`+1.9%`) |
| **`RT 7`** | M | 20.3 | 176.3 | 74.5 | $46.28 \to 45.15$ (`-2.4%`) | $822.9 \to 697.3$ (`-15.3%`) | $17.82 \to 22.34$ (`+25.4%`) | $56.98 \to 59.82$ (`+5.0%`) |

> **⚠️ Questionable Samples Excluded (`questionable: true` in `numbers.yaml`):**
> Three participants (`HIIT 7`, `RT 1`, `RT 5`) exhibit physiological response patterns strongly indicative of a **group label swap** (or severe sample/protocol contamination) in the published Source Data:
> - **`HIIT 7`**: Assigned to HIIT cycling yet had `-0.5%` $\dot{V}\text{O}_{2\text{peak}}$ change alongside a **`+60.5%` 1RM leg press gain** ($14.14 \to 22.69\text{ lb/kg FFM}$, the largest strength gain in the entire 14-person study) and `+3.8%` lean mass gain.
> - **`RT 1` & `RT 5`**: Assigned to Resistance Training yet had **`+12.1%` and `+13.1%` $\dot{V}\text{O}_{2\text{peak}}$ gains** and **`+253%` and `+84.3%` State 3 mitochondrial respiration gains**, while `RT 1`'s TEM mitochondrial density decreased (`0.760% -> 0.664%`) and their 1RM leg press gains (`+11.7%`, `+17.5%`) were the lowest in the RT cohort.
> Rather than guessing which labels were swapped, these 3 questionable records are marked `questionable: true` and excluded from `simulate_all_individuals()` by default (leaving `n=6` clean HIIT and `n=5` clean RT participants).

### Individual-Level Initialization & Simulation in `test_paper.py`
In `test_paper.py`, each of the 14 participants is initialized at their own **individual pre-training baseline** (`VO2_max_scale` scaled to their Pre $\dot{V}\text{O}_{2\text{peak}}$ and `V_mito` scaled to their Pre State 3 mitochondrial respiration), and simulated for 12 weeks through either the HIIT protocol or the RT protocol defined in `numbers.yaml`.
