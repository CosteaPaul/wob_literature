# Cardinale et al. (2021) — Short-Term Intensified Training Temporarily Impairs Mitochondrial Respiratory Capacity in Elite Endurance Athletes

* **Authors:** Cardinale DA, Gejl KD, Petersen KG, Nielsen J, Ørtenblad N, Larsen FJ
* **Year:** 2021
* **Journal:** *Journal of Applied Physiology*, 131(1), 388–400
* **DOI:** [10.1152/japplphysiol.00829.2020](https://doi.org/10.1152/japplphysiol.00829.2020) (PMID: `34110230`)
* **Companion Primary Trial Paper (Identical Cohort & Protocol):** Gejl KD, Thams LB, Hansen M, Rokkedal-Lausch T, Plomgaard P, Nybo L, Larsen FJ, Cardinale DA, Jensen K, Holmberg HC, Vissing K, Ørtenblad N (2017), *"No Superior Adaptations to Carbohydrate Periodization in Elite Endurance Athletes"*, *Medicine & Science in Sports & Exercise*, 49(12), 2486–2497, DOI: [10.1249/MSS.0000000000001377](https://doi.org/10.1249/MSS.0000000000001377) (PMID: `28723843`).

## Verbatim Abstract

> The maintenance of healthy and functional mitochondria is the result of a complex mitochondrial turnover and herein quality-control program that includes both mitochondrial biogenesis and autophagy of mitochondria. The aim of this study was to examine the effect of an intensified training load on skeletal muscle mitochondrial quality control in relation to changes in mitochondrial oxidative capacity, maximal oxygen consumption, and performance in highly trained endurance athletes. Elite endurance athletes (n = 27) performed high-intensity interval exercise followed by moderate-intensity continuous exercise 3 days per week for 4 wk in addition to their usual volume of training. Mitochondrial oxidative capacity, abundance of mitochondrial proteins, markers of autophagy, and antioxidant capacity of skeletal muscle were assessed in skeletal muscle biopsies before and after the intensified training period. The intensified training period increased several autophagy markers suggesting an increased turnover of mitochondrial and cytosolic proteins. In permeabilized muscle fibers, mitochondrial respiration was ~20% lower after training although some markers of mitochondrial density increased by 5%-50%, indicative of a reduced mitochondrial quality by the intensified training intervention. The antioxidative proteins UCP3, ANT1, and SOD2 were increased after training, whereas we found an inactivation of aconitase. In agreement with the lower aconitase activity, the amount of mitochondrial LON protease that selectively degrades oxidized aconitase was doubled. Together, this suggests that mitochondrial respiratory function is impaired during the initial recovery from a period of intensified endurance training whereas mitochondrial quality control is slightly activated in highly trained skeletal muscle.

## Experimental Protocol & Cohort

* **Cohort ($n = 26\text{–}27$ male elite endurance athletes — cyclists & triathletes):**
  * Baseline $\dot{V}\text{O}_{2\max} = 65.0\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$ (within $-0.69\;\text{SD}$ of our `M / young_adult / elite` prior of $69.9 \pm 7.1\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$).
* **4-Week Intensified Training Block (identical outcomes in low-CHO vs. high-CHO arms; Gejl et al. 2017):**
  * **3 days/week** of double-session cycling: **1 h morning HIIT** + 7 h recovery + **2 h afternoon MICT** ($9\;\text{h}\cdot\text{wk}^{-1}$ prescribed), performed **on top of** their usual endurance training volume ($\sim 15\;\text{h}\cdot\text{wk}^{-1}$ combined load).

## Key Quantitative Findings

1. **Permeabilized-fiber mitochondrial respiration (Cardinale 2021):** **$\sim -20\%$ ($0.80\times$ baseline)** in initial recovery after the 4-week intensified block, accompanied by **aconitase inactivation**, **2× LON protease** (degrading oxidized aconitase), and upregulated antioxidant defenses (`UCP3`, `ANT1`, `SOD2`).
2. **Mitochondrial content / density markers (Gejl 2017 & Cardinale 2021):** **Increased** — Citrate synthase (CS) activity rose **$+11\% \pm 5\%$ ($1.11\times$)** and protein density markers rose $+5\%\text{–}50\%$, directly demonstrating **decoupling of mitochondrial content (`V_mito`) from intrinsic respiratory quality (`Q_mito`)**.
3. **$\dot{V}\text{O}_{2\max}$ (Gejl 2017):** Increased **$+5\% \pm 1\%$ ($1.05\times$)**.
4. **30-min Time Trial power output (Gejl 2017 / Cardinale 2021):** Increased **$+5\% \pm 1\%$ ($1.05\times$)** when tested a few days after the intensified block.

## Model Diagnostic Significance

Alongside `flockhart_2021_excessive_hiit` ($-40\%$ intrinsic respiration in recreationally active adults doing $152\;\text{min}\cdot\text{wk}^{-1}$ all-out HIIT), Cardinale et al. (2021) shows a **smaller, transient $-20\%$ impairment** in **elite** endurance athletes — while mitochondrial content (`+11%` CS), $\dot{V}\text{O}_{2\max}$ (`+5%`), and 30-min TT power (`+5%`) all improved. Because `models/adaptation.ant` currently ties `legs_AeroCap` monotonically to `V_mito_total` without a separate intrinsic mitochondrial quality (`Q_mito`) state, it cannot simultaneously predict `+11%` mitochondrial content and `-20%` mitochondrial respiration.
