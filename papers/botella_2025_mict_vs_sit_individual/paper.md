# Botella et al. (2025) — Individual-Participant 8-Week MICT vs. Sprint-Interval Training (`SIT`) Dataset (`n = 23`)

* **Authors:** Botella J, Parr E, Caruana NJ,omi V, Kuang J, Garrett A, Lazarou M, Stroud DA, Bishop DJ
* **Year:** 2025
* **Journal:** *Nature Communications*, 16, 10841
* **DOI:** [10.1038/s41467-025-66625-8](https://doi.org/10.1038/s41467-025-66625-8) (PMID: `41326458`, PMCID: `PMC12769668`)

## Verbatim Abstract

> Exercise is a key lifestyle intervention for mitochondrial health, yet the molecular mechanisms by which different exercise prescriptions regulate mitochondrial remodeling remain unclear. We conducted an open-label counterbalanced randomized controlled trial (ACTRN12617001105336) and observed that sprint-interval exercise (SIE; n = 14), compared to moderate-intensity continuous exercise (MICE; n = 14), induces a mitochondrial stress signature and unfolded protein response (UPRmt). SIE triggers morphological and structural mitochondrial alterations along with activation of the integrated stress response (ISR) and mitochondrial quality control (MQC) pathways. Following eight weeks of training, moderate-intensity continuous training (MICT) increases mitochondrial content, complex I activity, and displays an enrichment of tricarboxylic acid (TCA) cycle and oxidative phosphorylation (OXPHOS) proteins, while sprint-interval training (SIT) improves respiratory function and upregulates pathways involved in 1-carbon metabolism and protein quality control. We identify COX7A2L accumulating in III2 + IV1 supercomplexes only after SIT. These findings elucidate how exercise intensity shapes mitochondrial remodeling, informing tailored exercise prescriptions.

## Why This Paper Is Here: Complete Per-Participant Pre/Post Data (`MICT 1–11` & `SIT 1–12`)

Botella et al. (2025) publishes the complete per-participant `Source Data` (`41467_2025_66625_MOESM4_ESM.xlsx`, Sheets `Fig 1B`, `Fig 5B`, `Fig 5C`, `SupFig5`, and `SupFig6`) across **23 recreationally active young men** ($\dot{V}\text{O}_{2\max} \approx 52.0 \pm 6.4\;\text{mL}\cdot\text{kg}^{-1}\cdot\text{min}^{-1}$, $\dot{W}_{\max} \approx 4.2\;\text{W}\cdot\text{kg}^{-1}$) who completed **29 supervised sessions over 8 weeks** ($3.625\;\text{sessions/wk}$) of either:
1. **High-Volume Moderate-Intensity Continuous Training (`MICT`, `n = 11`):** $90 \to 120\;\text{min}$ of continuous cycling at $\sim 90\text{–}100\%\;\text{LT}_1$ ($\sim 40\%\;\dot{W}_{\max}$, $680 \pm 200\;\text{kJ/session}$).
2. **Low-Volume All-Out Sprint-Interval Training (`SIT`, `n = 12`):** $6 \to 8 \times 30\;\text{s}$ all-out Wingate sprints ($\sim 185\%\;\dot{W}_{\max}$, $133 \pm 19\;\text{kJ/session}$) interspersed with $4\;\text{min}$ recovery.

### Key Divergent Physiological Findings Across the 23 Individuals:
- **Mitochondrial Content (`Citrate Synthase` & `TEM MitoVD %` — Figure 5B):**
  - High-volume `MICT` (`100 min/session`) drove a **+19.9% increase in Citrate Synthase (`CS`) activity** ($2.36 \to 2.83\;\text{mol}\cdot\text{h}^{-1}\cdot\text{kg protein}^{-1}$, fold `1.199x`) and **+19.3% increase in TEM Mitochondrial Volume Density (`MitoVD %`)** ($5.16\% \to 6.08\%$, fold `1.193x`), primarily via sustained recruitment of Type I (`Slow`) fibers (`M_legs_Slow_V_mito` $+24.5\%$).
  - Low-volume `SIT` (`3–4 min/session` of all-out sprints, $5\times$ less total work) produced a smaller **+11.1% whole-muscle `CS` increase** (`1.111x`), but selectively recruited Type II (`Fast`) fibers (`M_legs_Fast_V_mito` $+16.6\%$ vs. `Slow` $+10.5\%$).
- **Mitochondrial State 3 Respiration (`ETF + CI + CIIp` — Figure 5C):**
  - Despite lower bulk mitochondrial content expansion, `SIT` increased ex vivo State 3 respiration by **+19.0%** (`1.190x`, associated with `COX7A2L` respiratory supercomplex assembly and Type II fiber recruitment), whereas `MICT` averaged **+4.0%** (`1.040x`).
- **Endurance Performance (`20-km Time Trial`, `4-km Time Trial`, $\dot{V}\text{O}_{2\max}$ — Supp Figure 5):**
  - `MICT` improved 20-km time-trial power by **+12.1%** (`1.121x`) vs. **+6.7%** (`1.067x`) in `SIT`.
