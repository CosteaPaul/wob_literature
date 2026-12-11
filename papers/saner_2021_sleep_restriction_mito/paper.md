# Saner et al. (2021) — Exercise Mitigates Sleep-Loss-Induced Changes in Glucose Tolerance, Mitochondrial Function, Sarcoplasmic Protein Synthesis, and Diurnal Rhythms

* **Authors:** Saner NJ, Lee MJ, Kuang J, Pitchford NW, Roach GD, Garnham A, Genders AJ, Stokes T, Schroder EA, Huo Z, Esser KA, Phillips SM, Bishop DJ, Bartlett JD
* **Year:** 2021
* **Journal:** *Molecular Metabolism*, 43, 101110
* **DOI:** [10.1016/j.molmet.2020.101110](https://doi.org/10.1016/j.molmet.2020.101110) (PMID: `33137489`; PMCID: `PMC7704425`)

## Verbatim Abstract

> **Objective:** Sleep loss has emerged as a risk factor for the development of impaired glucose tolerance. The mechanisms underpinning this observation are unknown; however, both mitochondrial dysfunction and circadian misalignment have been proposed. Because exercise improves glucose tolerance and mitochondrial function, and alters circadian rhythms, we investigated whether exercise may counteract the effects induced by inadequate sleep.
>
> **Methods:** To minimize between-group differences of baseline characteristics, 24 healthy young males were allocated into one of the three experimental groups: a Normal Sleep (NS) group (8 h time in bed (TIB) per night, for five nights), a Sleep Restriction (SR) group (4 h TIB per night, for five nights), and a Sleep Restriction and Exercise group (SR+EX) (4 h TIB per night, for five nights and three high-intensity interval exercise (HIIE) sessions). Glucose tolerance, mitochondrial respiratory function, sarcoplasmic protein synthesis (SarcPS), and diurnal measures of peripheral skin temperature were assessed pre- and post-intervention.
>
> **Results:** We report that the SR group had reduced glucose tolerance post-intervention (mean change ± SD, P value, SR glucose AUC: 149 ± 115 A.U., P = 0.002), which was also associated with reductions in mitochondrial respiratory function (SR: -15.9 ± 12.4 pmol O2.s-1.mg-1, P = 0.001), a lower rate of SarcPS (FSR%/day SR: 1.11 ± 0.25%, P < 0.001), and reduced amplitude of diurnal rhythms. These effects were not observed when incorporating three sessions of HIIE during this period (SR+EX: glucose AUC 67 ± 57, P = 0.239, mitochondrial respiratory function: 0.6 ± 11.8 pmol O2.s-1.mg-1, P = 0.997, and SarcPS (FSR%/day): 1.77 ± 0.22%, P = 0.971).
>
> **Conclusions:** A five-night period of sleep restriction leads to reductions in mitochondrial respiratory function, SarcPS, and amplitude of skin temperature diurnal rhythms, with a concurrent reduction in glucose tolerance. We provide novel data demonstrating that these same detrimental effects are not observed when HIIE is performed during the period of sleep restriction. These data therefore provide evidence in support of the use of HIIE as an intervention to mitigate the detrimental physiological effects of sleep loss.

## Experimental Protocol & Cohort (Full-Text PMC7704425)

* **Cohort & Protocol:** Companion mitochondrial/metabolic paper on the identical $n = 24$ cohort ($n = 8$ per group) and 8-night sleep-lab protocol as Saner et al. (2020, *J Physiol*): 2 baseline nights ($8\;\text{h}$ TIB) + 5 intervention nights (`NS` $8\;\text{h}$, `SR` $4\;\text{h}$, `SR+EX` $4\;\text{h}$ + 3 cycling HIIE sessions of $10 \times 60\;\text{s}$ at $90\%\;W_{\text{peak}}$ on days 4, 5, 6).
* **Assays:** 75 g OGTT at 08:00 and *vastus lateralis* biopsy at 10:00 on day 3 (pre) and day 8 (post); high-resolution respirometry of permeabilized fibers `(ETF+CI+CII)P`, $D_2O$ sarcoplasmic protein synthesis (`SarcPS`, enriched in mitochondrial proteins), and wrist skin-temperature diurnal amplitude.

## Key Quantitative Findings (Full-Text Verified)

1. **Maximal Coupled Mitochondrial Respiration `(ETF+CI+CII)P` ($\text{pmol O}_2\cdot\text{s}^{-1}\cdot\text{mg}^{-1}$):**
   * `NS`: $80.8 \pm 14.0 \to 72.7 \pm 19.6$ ($P = 0.122$)
   * `SR`: **$88.4 \pm 24.6 \to 72.5 \pm 22.6$** ($\Delta = -15.9 \pm 12.4$, **$-18\%$**, 95% CI $[-25.6, -6.1]$, $P = 0.001$)
   * `SR+EX`: **$81.2 \pm 18.7 \to 80.5 \pm 24.0$** ($\Delta = +0.6 \pm 11.8$, $P = 0.997$; interaction $P = 0.032$; SR vs SR+EX diff $15.2 \pm 17.1$, $P = 0.029$)
2. **Sarcoplasmic Protein Synthesis (`SarcPS` FSR, $\%\cdot\text{day}^{-1}$):**
   * `SR`: **$1.11 \pm 0.25$**; `SR+EX`: **$1.77 \pm 0.22$**; between-group `SR − NS` $= -0.62 \pm 0.11$ ($P < 0.001$), `SR − SR+EX` $= -0.66 \pm 0.12$ ($P < 0.001$), `NS vs SR+EX` $= 0.04 \pm 0.10$ ($P > 0.999$).
3. **Glucose Tolerance (OGTT AUC, A.U.):**
   * `NS`: $677 \pm 188 \to 617 \pm 136$ ($P = 0.356$)
   * `SR`: $678 \pm 92 \to 827 \pm 56$ ($\Delta = +149 \pm 115$, $P = 0.002$)
   * `SR+EX`: $638 \pm 50 \to 705 \pm 71$ ($\Delta = +67 \pm 57$, $P = 0.239$)
4. **Diurnal Wrist Skin-Temperature Amplitude ($\Delta$, $^\circ\text{C}$):**
   * `NS` $-0.13 \pm 0.59$, `SR` $-0.74 \pm 0.57$ ($P = 0.008$), `SR+EX` $-0.60 \pm 0.47$ ($P = 0.008$) — note that diurnal skin-temperature amplitude still fell within `SR+EX`.

## Why This Paper Challenges the Current Adaptation Model

`models/adaptation.ant` models intrinsic mitochondrial respiratory quality (`Q_mito`), but currently drives `Q_mito` **only** via severe-domain exercise ROS (`ros_excess`). It has no sleep-debt / circadian-misalignment drag on `Q_mito` (needed to reproduce the $-18\%$ drop in sedentary `SR`) nor the exercise-turnover rescue observed in `SR+EX`.
