# Larsen et al. (2012) — Biomarkers of Mitochondrial Content (TEM vs. Cardiolipin, CS, ETC & OXPHOS)

* **Authors:** Larsen S, Nielsen J, Hansen CN, Nielsen LB, Wibrand F, Stride N, Schrøder HD, Boushel R, Helge JW, Dela F, Hey-Mogensen M
* **Year:** 2012
* **Journal:** *The Journal of Physiology*, 590.14, 3349–3360
* **DOI:** [10.1113/jphysiol.2012.230185](https://doi.org/10.1113/jphysiol.2012.230185) (PMID: `22586215`, PMCID: `PMC3459047`)
* **Full-Text Verified:** Extracted from the complete 12-page published PDF (*J. Physiol.* 590.14, pp. 3349–3360).

## ⚠️ Methodological Quality & Reliability Warning (`study_quality: trash`, `human_verified: true`)

**Do NOT cite Larsen et al. (2012) to justify treating Citrate Synthase (CS) enzyme activity as a reliable longitudinal proxy for skeletal muscle mitochondrial mass (`V_mito` / `Vv_mito`).** Upon full-text + Figure 3B human review:
1. Removing just the 2 extreme elite leverage points (or 3 extremes) from the $n = 13$ TEM sample collapses the CS-vs-TEM correlation inside the normal cohort range (`0.73–1.20×` median) to essentially **zero**.
2. Even across a 3.75× biological span (`4–15%` TEM) under ideal 12 h fasted resting biopsies, the two highest-TEM subjects have nearly identical TEM (`1.88×` vs. `1.98×`) yet ~50% different CS (`1.29×` vs. `1.92×`).
3. CS fails the authors' own validity bar ($R_c > 0.61$) against functional OXPHOS `GMS3` ($R_c = 0.58$) and is non-significant against `PGMSOct3` ($P = 0.055$).
4. Page 3357 explicitly acknowledges acute exercise regulation of CS (Tonkonogi et al. 1997), and the study contains zero longitudinal human training/detraining data.

## Verbatim Abstract

> Skeletal muscle mitochondrial content varies extensively between human subjects. Biochemical measures of mitochondrial proteins, enzyme activities and lipids are often used as markers of mitochondrial content and muscle oxidative capacity (OXPHOS). The purpose of this study was to determine how closely associated these commonly used biochemical measures are to muscle mitochondrial content and OXPHOS. Sixteen young healthy male subjects were recruited for this study. Subjects completed a graded exercise test to determine maximal oxygen uptake ($\dot{V}\text{O}_{2\text{peak}}$) and muscle biopsies were obtained from the vastus lateralis. Mitochondrial content was determined using transmission electron microscopy imaging and OXPHOS was determined as the maximal coupled respiration in permeabilized fibres. Biomarkers of interest were citrate synthase (CS) activity, cardiolipin content, mitochondrial DNA content (mtDNA), complex I–V protein content, and complex I–IV activity. Spearman correlation coefficient tests and Lin's concordance tests were applied to assess the absolute and relative association between the markers and mitochondrial content or OXPHOS. Subjects had a large range of $\dot{V}\text{O}_{2\text{peak}}$ (range 29.9–71.6 $\text{ml min}^{-1}\text{ kg}^{-1}$) and mitochondrial content (4–15% of cell volume). Cardiolipin content showed the strongest association with mitochondrial content followed by CS and complex I activities. mtDNA was not related to mitochondrial content. Complex IV activity showed the strongest association with muscle oxidative capacity followed by complex II activity. We conclude that cardiolipin content, and CS and complex I activities are the biomarkers that exhibit the strongest association with mitochondrial content, while complex IV activity is strongly associated with OXPHOS capacity in human skeletal muscle.

*(Note: Abstract mentions "Spearman", whereas Methods p. 3353 and Table 2 report Pearson $r$ and Lin's concordance coefficient $R_c$.)*

## Study Design & Methods (pp. 3350–3353)

* **Cohort (Table 1, $n = 16$ recruited; $n = 13$ with valid TEM):** Healthy non-smoking young males ($24.3 \pm 0.9\text{ yr}$, BMI $23.4 \pm 0.5$, fat mass $14.0 \pm 1.7\%$, MHC I $49.9 \pm 4.0\%$ [range 22.8–78.7%], MHC IIa $43.0 \pm 2.8\%$, MHC IIx $7.2 \pm 1.8\%$), intentionally recruited across an extreme cross-sectional fitness span: **$\dot{V}\text{O}_{2\text{peak}} = 50.0 \pm 2.4\text{ mL}\cdot\text{min}^{-1}\cdot\text{kg}^{-1}$ (range $29.9\text{--}71.6$, 2.39× span)** and **TEM mitochondrial fractional area $4\text{--}15\%$ of cell volume (3.75× span)**. Three biopsies failed TEM quality control, leaving **$n = 13$** for TEM volume density and cristae area.
* **Biopsy standardization:** Vastus lateralis biopsy (~200 mg) obtained after a **12 h overnight fast + 30 min supine rest** (no prior acute exercise), split for: (1) Oroboros O2k saponin-permeabilized fibre respirometry (`GM3`, `GMS3`, `Oct3`, `TMPD+Asc`, `PGMSOct3`), (2) TEM stereology (IMF + SS at $\times 20{,}000$; cristae surface area at $\times 80{,}000$), and (3) snap-frozen homogenates for CS activity (TissueLyser II, per g wet weight), cardiolipin (TLC, per mg dry weight), ETC Complex I–IV spectrophotometry, OXPHOS WB (Complex I–V), and mtDNA qPCR.
* **Lin's concordance ($R_c$):** Computed on relative values normalized to the median mitochondrial-content subject (`1.0`). Threshold for validity set by authors at $R_c > 0.61$ ("substantial concordance").

## Complete Published Table 2 — Cross-Sectional Correlations & Lin's Concordance ($n = 13$ for TEM, $n = 16$ for OXPHOS)

| Biomarker / Measure | Range | TEM Mito $V_v$ ($r$, $P$, $R_c$) | Cristae Area ($r$, $P$, $R_c$) | `GMS3` OXPHOS ($r$, $P$, $R_c$) | `PGMSOct3` ($r$, $P$, $R_c$) |
| --- | --- | --- | --- | --- | --- |
| **TEM Mito fractional area** ($\mu\text{m}^2/\mu\text{m}^2$) | **0.04–0.15** (3.75×) | — | **0.93**, $<0.001$, **0.91** | **0.81**, 0.001, 0.58 | 0.65, 0.03, 0.56 |
| Total cristae surface area ($\text{m}^2/\text{cm}^2$) | 1.3–6.1 (4.69×) | 0.93, $<0.001$, 0.91 | — | 0.75, 0.003, 0.49 | 0.66, 0.03, 0.50 |
| `GMS3` ($\text{pmol}\cdot\text{s}^{-1}\cdot\text{mg}^{-1}$) | 51–115 (2.25×) | 0.81, 0.001, 0.58 | 0.75, 0.003, 0.49 | — | 0.58, 0.03, 0.42 |
| `PGMSOct3` ($\text{pmol}\cdot\text{s}^{-1}\cdot\text{mg}^{-1}$) | 46–93 (2.02×) | 0.65, 0.03, 0.56 | 0.66, 0.03, 0.50 | 0.58, 0.03, 0.42 | — |
| `TMPD+Asc` respiration (Complex IV, Fig. 3H) | — | **0.94**, $<0.001$, **0.74** | — | — | — |
| **Cardiolipin** ($\mu\text{g}\cdot(\text{mg dw})^{-1}$) | **1.8–7.1** (3.94×) | **0.86**, $<0.001$, **0.85** | 0.73, 0.005, 0.67 | 0.70, 0.003, 0.58 | 0.50, 0.07, — |
| **Citrate synthase (CS)** ($\mu\text{mol}\cdot\text{g}^{-1}\cdot\text{min}^{-1}$) | **76–233** (3.07×) | **0.84**, $<0.001$, **0.80** | 0.72, 0.005, 0.64 | **0.66**, 0.006, **0.58** | **0.52**, **0.055 (n.s.)**, — |
| Complex I activity ($\text{U}\cdot(\text{g ww})^{-1}$) | 5.6–18.2 | 0.78, 0.002, 0.77 | 0.76, 0.003, 0.71 | 0.52, 0.048, 0.41 | 0.34, 0.25, — |
| Complex II protein (AU) | 0.59–2.60 | 0.73, 0.005, 0.72 | 0.72, 0.006, 0.71 | 0.48, 0.06, — | 0.55, 0.04, 0.49 |
| Complex IV activity ($\text{U}\cdot(\text{g ww})^{-1}$) | 48–176 | 0.79, 0.001, 0.71 | 0.75, 0.003, 0.64 | **0.69**, 0.004, **0.64** | 0.34, 0.25, — |
| Complex V protein (AU) | 0.40–2.24 | 0.74, 0.004, 0.69 | 0.75, 0.003, 0.70 | 0.65, 0.006, 0.54 | 0.59, 0.03, 0.48 |
| Complex II activity ($\text{U}\cdot(\text{g ww})^{-1}$) | 4.8–17.2 | 0.73, 0.004, 0.67 | 0.63, 0.02, 0.54 | 0.68, 0.005, 0.63 | 0.33, 0.27, — |
| Complex III activity ($\text{U}\cdot(\text{g ww})^{-1}$) | 16–70 | 0.70, 0.01, 0.60 | 0.62, 0.02, 0.52 | 0.64, 0.01, 0.59 | 0.39, 0.19, — |
| mtDNA ($\text{copies}\cdot(\text{mg ww})^{-1}$) | $8.32\text{--}34.6 \times 10^7$ | **0.35**, **0.23 (n.s.)**, — | 0.31, 0.30, — | 0.46, 0.07, — | 0.50, 0.07, — |
| Complex I protein (AU) | 0.1–1.24 | 0.19, 0.54 (n.s.), — | 0.30, 0.32, — | 0.22, 0.42, — | 0.27, 0.36, — |

## Critical Audit of the CS $r = 0.84$ ($R_c = 0.80$) Claim & Modeling Policy Impact

Close inspection of **Figure 3B (p. 3356)**, **Table 2 (p. 3354)**, and **Discussion (p. 3357)** reveals why citing Larsen (2012) to treat CS activity as a clean longitudinal proxy for `V_mito` is a serious trap:

1. **Severe range-extension / leverage artifact ($n = 13$):** The $r = 0.84$ correlation is achieved only by recruiting across an extreme **3.75×** cross-sectional mitochondrial span ($4\text{--}15\%$ TEM; $\dot{V}\text{O}_{2\text{peak}}$ $29.9\text{--}71.6\text{ mL/kg/min}$). In Figure 3B, **three extreme leverage points** ($x \approx 0.50$, $x \approx 1.88$, $x \approx 1.98$) carry almost the entire slope; inside the middle cluster of ~9 subjects ($0.73\text{--}1.20\times$ median — a $\pm 30\%$ span larger than most 4–8 week human interventions), CS forms a **nearly flat scatter cloud** ($y \approx 0.75\text{--}1.08$) with essentially zero visual trend.
2. **Large residual error (~20–22% CV) even under maximally standardized resting conditions:** With $R^2 = 0.706$, ~29.4% of cross-sectional variance remains unexplained even after 12 h fasting and 30 min rest. The two highest-TEM subjects have nearly identical TEM ($1.88\times$ vs $1.98\times$ median) yet differ by **~50% in CS activity** ($1.29\times$ vs $1.92\times$).
3. **Sub-unit slope ($\approx 0.68$) & positive intercept ($\approx 0.27$):** Figure 3B's dashed regression line is systematically shallower than the 45° identity line (CS span $3.07\times$ vs. TEM span $3.75\times$), explaining why Lin's concordance drops to $R_c = 0.80$.
4. **Weak/non-significant link to functional muscle OXPHOS:** CS fails Larsen's own validity bar ($R_c > 0.61$) against `GMS3` ($r = 0.66, R_c = 0.58$) and is **not statistically significant** against physiological multi-substrate `PGMSOct3` ($r = 0.52, P = 0.055$).
5. **Acute exercise confounding & zero human longitudinal data:** Larsen et al. (p. 3357) explicitly warn that *"in contrast to cardiolipin, CS activity can be acutely regulated by exercise (Tonkonogi et al. 1997)"* (where a single prolonged exercise bout altered CS activity). Furthermore, Larsen (2012) is **strictly cross-sectional**; the only longitudinal TEM-vs-CS reference cited (Reichmann et al. 1985) is chronic electrical stimulation in rabbit tibialis anterior (+400–600% mitochondrial increase).

## Mechanistic Constraints Tested in `main.ant`

Beyond grounding our CS observation-noise policy, Larsen et al. (2012) directly tests two structural relationships in the acute model (`models/main.ant`):

1. **Near-constant cristae density $\implies$ linear fibre OXPHOS vs. `V_mito`:** TEM mitochondrial fractional area and total cristae surface area correlate at $r = 0.93, R_c = 0.91$, and permeabilized fibre `TMPD+Asc` ($r = 0.94$) / `GMS3` ($r = 0.81$) scale tightly with TEM $V_v$. In `main.ant`, unthrottled oxidative flux scales linearly with `V_mito_scale` when `Q_mito` is constant.
2. **Sub-proportional whole-body $\dot{V}\text{O}_{2\text{peak}}$ scaling vs. TEM mitochondrial span:** Across Larsen's cohort, $\dot{V}\text{O}_{2\text{peak}}$ spanned **$2.39\times$** ($29.9\text{--}71.6\text{ mL/min/kg}$) while TEM mitochondrial content spanned **$3.75\times$** ($4\text{--}15\%$). In `main.ant`, emergent `measure_acute_vo2max` reproduces this sub-proportional scaling and shows a smooth transition from peripheral limitation at low TEM (`4%`) to central delivery limitation at high TEM (`15%`).
