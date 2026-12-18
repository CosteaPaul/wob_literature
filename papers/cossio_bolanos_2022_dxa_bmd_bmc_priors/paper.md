# Cossio-Bolanos et al. (2022) — Whole-Body DXA Bone Mineral Density & Content Priors Across Sex and Age (5–80 yr)

* **Authors:** Cossio-Bolanos M, Vidal-Espinoza R, Fuentes-Lopez J, Castelli Correia de Campos LF, Andruske CL, Urra-Albornoz C, Alvear Vasquez F, Gomez-Campos R
* **Year:** 2022
* **Journal:** *PeerJ*, 10, e13092
* **DOI:** [10.7717/peerj.13092](https://doi.org/10.7717/peerj.13092) (PMID: `35345584`, PMCID: `PMC8957281`)

## Verbatim Abstract

> Background: The assessment of bone health throughout the life cycle is essential to determine fracture risk. The objectives of the work were (a) compare bone mineral density and content with international references from the United States, (b) determine maximum bone mass, (c) propose references for bone health measurements from ages 5 to 80 years old. Methods: Research was carried out on 5,416 subjects. Weight and height were measured. Body Mass Index (BMI) was calculated. The total body was scanned using dual energy X-ray absorptiometry (DXA). Information was extracted from the bone health measures (bone mineral density (BMD) and bone mineral content (BMC)) for both sexes, according to pediatric and adult software. Results and Discussion: Differences were identified between the mean values of Chilean and American men for BMD (~0.03 to 0.11 g/cm2) and BMC (~0.15 to 0.46 g). Chilean females showed average values for BMD similar to the US references (~−0.01 to 0.02 g/cm2). At the same time, they were relatively higher for BMC (~0.07 to 0.33 g). The cubic polynomial regression model reflected a relationship between BMD and BMC with chronological age in both sexes. For males, R2 was higher (R2 = 0.72 and 0.75) than for females (R2 = 0.59 and 0.66). The estimate of maximum bone mass (MBM) for males emerged at 30 years old (1.45 ± 0.18 g/cm2 of BMD and 3.57 ± 0.60 g of BMC) and for females at age 28 (1.22 ± 0.13 g/cm2 of BMD and 2.57 ± 0.44 g of BMC). The LMS technique was used to generate smoothed percentiles for BMD and BMC by age and sex. Results showed that maximum bone mass occurred in females at age 28 and in males at 30. Reference values obtained from this research may be used to evaluate bone health, diagnose bone fragility and osteoporosis in individuals and regional population groups.

## Extracted Full-Text Adult Reference Table (Table 1, `PMC8957281`)

Note: In Table 1 of the original article, BMC values are reported in **kg** (despite the column header typo `g`; e.g., `3.07 ± 0.44 kg` for 20–30 yr males) and BMD in **g/cm²** (header typo `g/m2`).

| Sex | Age (yr) | $n$ | Mass (kg) | Height (cm) | Whole-Body BMD (g/cm²) | Whole-Body BMC (kg) | BMC / Mass (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Male | 20–30 | 322 | `77.3 ± 12.3` | `173.1 ± 6.7` | **`1.29 ± 0.12`** | **`3.07 ± 0.44`** | `3.97%` |
| Male | 30–40 | 37 | `82.9 ± 12.8` | `175.3 ± 9.4` | `1.29 ± 0.18` | `3.13 ± 0.68` | `3.78%` |
| Male | 40–50 | 32 | `84.3 ± 15.4` | `170.0 ± 5.5` | `1.23 ± 0.11` | `2.91 ± 0.34` | `3.45%` |
| Male | 60–70 | 43 | `81.5 ± 13.0` | `167.9 ± 6.6` | `1.20 ± 0.13` | `2.83 ± 0.44` | `3.47%` |
| Male | 70–80 | 39 | `80.4 ± 12.7` | `166.1 ± 6.3` | **`1.18 ± 0.14`** | **`2.75 ± 0.38`** | `3.42%` |
| Female | 20–30 | 240 | `64.3 ± 12.5` | `160.6 ± 6.1` | **`1.14 ± 0.09`** | **`2.29 ± 0.30`** | `3.56%` |
| Female | 30–40 | 71 | `69.5 ± 10.6` | `159.8 ± 8.0` | `1.14 ± 0.09` | `2.33 ± 0.27` | `3.35%` |
| Female | 40–50 | 110 | `70.0 ± 11.2` | `157.6 ± 6.7` | `1.12 ± 0.10` | `2.27 ± 0.27` | `3.24%` |
| Female | 50–60 | 163 | `70.4 ± 12.4` | `156.2 ± 5.6` | `1.08 ± 0.11` | `2.16 ± 0.27` | `3.07%` |
| Female | 60–70 | 293 | `69.9 ± 11.3` | `153.0 ± 6.7` | `1.03 ± 0.11` | `2.05 ± 0.28` | `2.93%` |
| Female | 70–80 | 218 | `67.7 ± 12.3` | `151.1 ± 6.3` | **`0.97 ± 0.13`** | **`1.94 ± 0.33`** | `2.87%` |

## Why This Paper Is Here: Sex- and Age-Stratified Bone Mass & Density Priors

Provides full-cohort ($N = 5{,}416$) DXA means and population SDs (CV ≈ `8–13%` for BMD, `13–15%` for BMC) to anchor the conserved body-mass partition (`Body_Mass = Fat + Muscle + Bone + Organ_Residual`) and acute bone-density uncertainty intervals in `wob_physio` (`priors.yaml`, `acute.py`, `bone.ant`):
* Peak bone mass occurs around age 28 (F) – 30 (M).
* Post-menopausal female BMD declines ~15% by age 70–80 (`1.14 → 0.97 g/cm²`) vs. ~8.5% in males (`1.29 → 1.18 g/cm²`), directly driving higher acute bone microstrain ($\varepsilon \propto E^{-1} \propto \rho^{-3}$) and wider fracture risk CIs with age.
