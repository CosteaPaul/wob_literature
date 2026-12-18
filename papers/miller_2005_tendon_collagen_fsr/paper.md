# Miller et al. (2005) — Coordinated Collagen & Muscle Protein Synthesis in Human Patellar Tendon and Quadriceps

* **Authors:** Miller BF, Olesen JL, Hansen M, Døssing S, Crameri RM, Welling RJ, Langberg H, Flyvbjerg A, Kjaer M, Babraj JA, Smith K, Rennie MJ
* **Year:** 2005
* **Journal:** *The Journal of Physiology*, 567(Pt 3), 1021–1033
* **DOI:** [10.1113/jphysiol.2005.093690](https://doi.org/10.1113/jphysiol.2005.093690) (PMID: `16002437`)

## Verbatim Abstract

> We hypothesized that an acute bout of strenuous, non-damaging exercise would increase rates of protein synthesis of collagen in tendon and skeletal muscle but these would be less than those of muscle myofibrillar and sarcoplasmic proteins. Two groups (n = 8 and 6) of healthy young men were studied over 72 h after 1 h of one-legged kicking exercise at 67% of maximum workload (W(max)). To label tissue proteins in muscle and tendon primed, constant infusions of [1-(13)C]leucine or [1-(13)C]valine and flooding doses of [(15)N] or [(13)C]proline were given intravenously, with estimation of labelling in target proteins by gas chromatography-mass spectrometry. Patellar tendon and quadriceps biopsies were taken in exercised and rested legs at 6, 24, 42 or 48 and 72 h after exercise. The fractional synthetic rates of all proteins were elevated at 6 h and rose rapidly to peak at 24 h post exercise (tendon collagen (0.077% h(-1)), muscle collagen (0.054% h(-1)), myofibrillar protein (0.121% h(-1)), and sarcoplasmic protein (0.134% h(-1))). The rates decreased toward basal values by 72 h although rates of tendon collagen and myofibrillar protein synthesis remained elevated. There was no tissue damage of muscle visible on histological evaluation. Neither tissue microdialysate nor serum concentrations of IGF-I and IGF binding proteins (IGFBP-3 and IGFBP-4) or procollagen type I N-terminal propeptide changed from resting values. Thus, there is a rapid increase in collagen synthesis after strenuous exercise in human tendon and muscle. The similar time course of changes of protein synthetic rates in different cell types supports the idea of coordinated musculotendinous adaptation.

## Why This Paper Is Here: Acute Tendon Collagen Turnover Window (0–72 h)

Miller et al. (2005) establish the **acute post-exercise fractional synthetic rate (FSR)** time-course in human patellar tendon versus quadriceps muscle after 1 h of one-legged kicking at 67% $W_{\max}$:

1. **Peak synthesis at 24 h post-exercise, still elevated at 72 h:**
   * Tendon collagen FSR peaks at **`0.077% h⁻¹`** (~1.85%/day), ~64% of the peak myofibrillar FSR (**`0.121% h⁻¹`**) and ~57% of sarcoplasmic FSR (**`0.134% h⁻¹`**).
   * Muscle collagen FSR peaks at **`0.054% h⁻¹`**.
   * Tendon collagen synthesis remains elevated through **72 h**, defining the multi-day remodeling window that high-frequency/two-a-day high-load training can outpace.
2. **Open Model Discrepancy:**
   * `wob_human_physiology` does not yet include `tendon.ant` or expose an acute/post-bout tendon collagen fractional synthetic rate (`Tendon_collagen_FSR_pct_h`).
