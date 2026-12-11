# Hausswirth et al. (2014) — Evidence of Disturbed Sleep and Increased Illness in Overreached Endurance Athletes

* **Authors:** Hausswirth C, Louis J, Aubry A, Bonnet G, Duffield R, Le Meur Y
* **Year:** 2014
* **Journal:** *Medicine & Science in Sports & Exercise*, 46(5), 1036–1045
* **DOI:** [10.1249/MSS.0000000000000177](https://doi.org/10.1249/MSS.0000000000000177) (PMID: `24091995`)

## Verbatim Abstract

> **Purpose:** This study aimed to examine whether (i) objective markers of sleep quantity and quality are altered in endurance athletes experiencing overreaching in response to an overload training program and (ii) potential reduced sleep quality would be accompanied with a higher prevalence of upper respiratory tract infections in this population.
>
> **Methods:** Twenty-seven trained male triathletes were randomly assigned to either overload (n = 18) or normal (CTL, n = 9) training groups. Respective training programs included a 1-wk moderate training phase followed by a 3-wk period of overload or normal training, respectively, and then a subsequent 2-wk taper. Maximal aerobic power and oxygen uptake (VO2max) from incremental cycle ergometry were measured after each phase, whereas mood states and incidences of illness were determined from questionnaires. Sleep was monitored every night of the 6 wk using wristwatch actigraphy.
>
> **Results:** Of the 18 overload training group subjects, 9 were diagnosed as functionally overreached (F-OR) after the overload period, as based on declines in performance and VO2max with concomitant high perceived fatigue (P < 0.05), whereas the other 9 overload subjects showed no decline in performance (AF, P > 0.05). There was a significant time-group interaction for sleep duration (SD), sleep efficiency (SE), and immobile time (IT). Only the F-OR group demonstrated a decrease in these three parameters (-7.9% ± 6.7%, -1.6% ± 0.7%, and -7.6% ± 6.6% for SD, SE, and IT, respectively, P < 0.05), which was reversed during the subsequent taper phase. Higher prevalence of upper respiratory tract infections were also reported in F-OR (67%, 22%, and 11% incidence rate for F-OR, AF, and CTL, respectively).
>
> **Conclusion:** This study confirms sleep disturbances and increased illness in endurance athletes who present with symptoms of F-OR during periods of high volume training.

## Experimental Protocol & Extraction Notes

* **Cohort:** $n = 27$ trained male triathletes randomly assigned to overload ($n = 18$, retrospectively stratified into $n = 9$ functionally overreached `F-OR` and $n = 9$ acutely fatigued `AF`) or control (`CTL`, $n = 9$).
* **Phases:** 1-wk moderate training baseline $\to$ 3-wk overload (or normal training in `CTL`) $\to$ 2-wk taper.
* **Extraction provenance:** Outcome numbers below are verified directly from the PubMed / Europe PMC abstract. Full-text PDF was paywalled/unreadable during extraction, so the `training_program` durations/intensities in `numbers.yaml` are representative triathlete overload approximations (marked `human_verified: false`) until full-text verification.

## Key Quantitative Findings (Verified from Abstract)

1. **Sleep duration (`SD`) in `F-OR`:** **$-7.9\% \pm 6.7\%$** ($P < 0.05$), reversed during the 2-wk taper.
2. **Sleep efficiency (`SE`) in `F-OR`:** **$-1.6\% \pm 0.7\%$** ($P < 0.05$), reversed during the 2-wk taper.
3. **Immobile time (`IT`) in `F-OR`:** **$-7.6\% \pm 6.6\%$** ($P < 0.05$), reversed during the 2-wk taper.
4. **Upper respiratory tract infections (URTI):** `F-OR` $67\%$, `AF` $22\%$, `CTL` $11\%$.

## Why This Paper Challenges the Current Adaptation Model

`models/adaptation.ant` currently tracks `Overtraining_load`, `Q_mito`, and `VO2_max_scale`, but has **no sleep efficiency (`Sleep_eff`) or sleep duration (`Sleep_duration_rel`) state/readout** coupled to sustained overload / nocturnal repair-inflammatory load and reversing on taper.
