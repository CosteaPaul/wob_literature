# Killer et al. (2017) — Evidence of Disturbed Sleep and Mood State in Well-Trained Athletes During Short-Term Intensified Training With and Without a High Carbohydrate Nutritional Intervention

* **Authors:** Killer SC, Svendsen IS, Jeukendrup AE, Gleeson M
* **Year:** 2017
* **Journal:** *Journal of Sports Sciences*, 35(14), 1402–1410
* **DOI:** [10.1080/02640414.2015.1085589](https://doi.org/10.1080/02640414.2015.1085589) (PMID: `26406911`)

## Verbatim Abstract

> Few studies have investigated the effects of exercise training on sleep physiology in well-trained athletes. We investigated changes in sleep markers, mood state and exercise performance in well-trained cyclists undergoing short-term intensified training and carbohydrate nutritional intervention. Thirteen highly-trained male cyclists (age: 25 ± 6y, VO2max: 72 ± 5 ml/kg/min) participated in two 9-day periods of intensified training while undergoing a high (HCHO) or moderate (CON) carbohydrate nutritional intervention before, during and after training sessions. Sleep was measured each night via wristwatch actigraphy. Mood state questionnaires were completed daily. Performance was assessed with maximal oxygen uptake ([Formula: see text]. Percentage sleep time fell during intensified training (87.9 ± 1.5 to 82.5 ± 2.3%; p < 0.05) despite an increase in time in bed (456 ± 50 to 509 ± 48 min; p = 0.02). Sleep efficiency decreased during intensified training (83.1 ± 5.3 to 77.8 ± 8.6%; p < 0.05). Actual sleep time was significantly higher in CON than HCHO throughout intensified training. Mood disturbance increased during intensified training and was higher in CON than HCHO (p < 0.05). Performance in the [Formula: see text] exercise protocol fell significantly with intensified training. The main findings of this study were that 9-days of intensified training in highly-trained cyclists resulted in significant and progressive declines in sleep quality, mood state and maximal exercise performance.

## Experimental Protocol & Extraction Notes

* **Cohort:** $n = 13$ highly-trained male cyclists, age $25 \pm 6\;\text{yr}$, $\dot{V}\text{O}_{2\max} = 72 \pm 5\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$.
* **Design:** Crossover of two 9-day intensified training periods with high-carbohydrate (`HCHO`) vs moderate-carbohydrate (`CON`) intake before, during, and after sessions.
* **Extraction provenance:** Outcome numbers are verified directly from the PubMed / Europe PMC abstract. Full-text PDF was paywalled/unreadable during extraction, so the daily session duration/intensity in `numbers.yaml` is a representative 9-day elite cycling intensified block approximation (`human_verified: false`) until full-text verification.

## Key Quantitative Findings (Verified from Abstract)

1. **Sleep efficiency (`SE`):** Fell from **$83.1 \pm 5.3\%$ to $77.8 \pm 8.6\%$** (**$-5.3$ percentage points**, $p < 0.05$).
2. **Percentage sleep time:** Fell from **$87.9 \pm 1.5\%$ to $82.5 \pm 2.3\%$** (**$-5.4$ percentage points**, $p < 0.05$) despite **time in bed increasing** from $456 \pm 50$ to $509 \pm 48\;\text{min}$ ($p = 0.02$).
3. **Carbohydrate dissociation:** High-CHO feeding improved mood relative to `CON` ($p < 0.05$) but did **not** rescue sleep quality (actual sleep time was higher in `CON` than `HCHO`).

## Why This Paper Challenges the Current Adaptation Model

1. `models/adaptation.ant` does not yet predict nocturnal `Sleep_eff` degradation during short-term (9-day) intensified training.
2. Mechanistically, the failure of high-CHO to rescue sleep efficiency demonstrates that **glycogen depletion alone is not the sole cause of sleep fragmentation** during intensified training — supporting a direct nocturnal repair / thermal / inflammatory load pathway.
