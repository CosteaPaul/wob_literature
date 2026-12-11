# Skein et al. (2011) — Intermittent-Sprint Performance and Muscle Glycogen After 30 h of Sleep Deprivation

* **Authors:** Skein M, Duffield R, Edge J, Short MJ, Mündel T
* **Year:** 2011
* **Journal:** *Medicine & Science in Sports & Exercise*, 43(7), 1301–1311
* **DOI:** [10.1249/MSS.0b013e31820abc5a](https://doi.org/10.1249/MSS.0b013e31820abc5a) (PMID: `21200339`)

## Verbatim Abstract

> **Purpose:** The aim of this study was to determine the effects of 30 h of sleep deprivation on consecutive-day intermittent-sprint performance and muscle glycogen content.
>
> **Methods:** Ten male, team-sport athletes performed a single-day "baseline" session and two consecutive-day experimental trials separated either by a normal night's sleep (CONT1 and CONT2) or no sleep (SDEP1 and SDEP2). Each session included a 30-min graded exercise run and 50-min intermittent-sprint exercise protocol, including a 15-m maximal sprint every minute and self-paced exercise bouts of varying intensities. Muscle biopsies were extracted before and after exercise during the baseline session and before exercise on day 2 during experimental trials. Voluntary force and activation of the right quadriceps, nude mass, HR, core temperature, capillary blood lactate and glucose, RPE, and a modified POMS were recorded before, after, and during the exercise protocols.
>
> **Results:** Mean sprint times were slower on SDEP2 (2.78±0.17 s) compared with SDEP1 (2.70±0.16 s) and CONT2 (2.74±0.15 s, P<0.05). Distance covered during self-paced exercise was reduced during SDEP2 during the initial 10 min compared with SDEP1 and during the final 10 min compared with CONT2 (P<0.05). Muscle glycogen concentration was lower before exercise on SDEP2 (209±60 mmol·kg dry weight) compared with CONT2 (274±54 mmol·kg dry weight, P=0.05). Voluntary force and activation were reduced on day 2 of both conditions; however, both were lower in SDEP2 compared with CONT2 (P<0.05). Sleep loss did not affect RPE but negatively affected POMS ratings (P<0.05).
>
> **Conclusions:** Sleep loss and associated reductions in muscle glycogen and perceptual stress reduced sprint performance and slowed pacing strategies during intermittent-sprint exercise for male team-sport athletes.

## Experimental Protocol & Extraction Notes

* **Cohort:** $n = 10$ male team-sport athletes (crossover design: `CONT` normal sleep vs `SDEP` 30 h total sleep deprivation between consecutive-day trials).
* **Session:** Each day comprised a $30\;\text{min}$ graded run + $50\;\text{min}$ intermittent-sprint protocol ($80\;\text{min}$ total glycolytic locomotor work).
* **Extraction provenance:** All outcome values below are verified directly from the PubMed / Europe PMC abstract. Full text is closed access, so age/mass and baseline-day glycogen values are omitted until full-text verification (`human_verified: false`).

## Key Quantitative Findings (Verified from Abstract)

1. **Day-2 Pre-Exercise Muscle Glycogen:** `SDEP2` **$209 \pm 60$** vs `CONT2` **$274 \pm 54\;\text{mmol}\cdot\text{kg}^{-1}$ dw** (**ratio $0.763$ / $-23.7\%$**, $P = 0.05$).
2. **Mean 15-m Sprint Time:** `SDEP2` $2.78 \pm 0.17\;\text{s}$ vs `SDEP1` $2.70 \pm 0.16\;\text{s}$ and `CONT2` $2.74 \pm 0.15\;\text{s}$ ($P < 0.05$).
3. **Neuromuscular Drive:** Right quadriceps voluntary force and voluntary activation were significantly lower on `SDEP2` compared with `CONT2` ($P < 0.05$).

## Why This Paper Challenges the Current Adaptation Model

`models/adaptation.ant` models a conserved locomotor `Glycogen` pool (`k_glyc_refill = 0.72 day^-1`) and `Neural_drive`, but neither is coupled to `sleep_opportunity_h` / `Sleep_debt` yet. Under 30 h of sleep deprivation between consecutive high-glycolytic days, the model currently predicts identical Day-2 glycogen (`ratio = 1.000`) instead of the empirical `~0.76x` reduction.
