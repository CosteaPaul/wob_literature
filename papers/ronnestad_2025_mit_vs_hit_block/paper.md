# Rønnestad et al. (2025) — 1-Week Moderate- vs. High-Intensity Interval Block in Well-Trained Cyclists

- **Citation:** Rønnestad BR, Odden IU, Solum KS, Rustaden AM, Hamarsland H, Hammarström D, Nygaard H, Mølmen KS (2025). *Block Training With Moderate- or High-Intensity Intervals Both Improve Endurance Performance in Well-Trained Cyclists.* **European Journal of Sport Science**, 25(11):e70067.
- **DOI:** [10.1002/ejsc.70067](https://doi.org/10.1002/ejsc.70067)
- **PMID:** 41169000 · **PMCID:** PMC12575440

## Verbatim Abstract

> The purpose of this study was to compare the effects of a 1-week block of moderate-intensity interval training (MIT) and high-intensity interval training (HIT) in well-trained cyclists. Cyclists (♀ = 1; ♂ = 21; maximal oxygen uptake (V̇O2max) = 69.5 (6.0) mL·min−1·kg−1) performed both a MIT block involving 6 sessions over 7 days (5–7 × 10–14-min work intervals, rate of perceived exertion (RPE): 14.5 (0.3)) and a HIT block involving 5 sessions over 6 days (5 × 8.75-min with multiple short intervals, RPE: 17.1 (0.4)). Post-testing was performed after 6 days of active recovery, and blocks were separated by 2 months. Testing included 15-min maximal cycling power (PO15min), 10 s maximal sprint power (PO10sec), and power output at a blood lactate concentration of 4 mmol·L−1 (PO4mmol). Both the MIT and HIT block improved PO15min (4.9 (8.7)% and 2.8 (5.3)%, respectively), with no difference between blocks (p = 0.44). MIT displayed greater improvement than HIT in PO4mmol (4.5 (4.5)% vs. 2.1 (2.7)%, respectively, p = 0.03, moderate effect size (ES)), while HIT had a moderate ES compared to MIT for improvement in PO10sec (1.5 (3.7)% vs. −1.5 (7.3)%, respectively), that was not significant (p = 0.08). No differences were observed between blocks in changes in V̇O2max (p = 0.43) or measures of gross efficiency (p range = 0.43–0.79). However, MIT induced a larger increase in % of V̇O2max at PO4mmol compared to HIT (1.2 (3.4)%-points vs. −0.9 (2.5)%-points, respectively, p = 0.02, moderate ES). In conclusion, both a MIT block (lower work interval intensity but longer work duration) and a HIT block (higher work interval intensity but shorter work duration) can improve endurance performance determinants and PO15min with some work intensity-specific adaptations.

## Physiological Relevance to `models/adaptation.ant`

This within-subject crossover trial in `n = 22` young well-trained/professional cyclists (11 Level 5 professional, 8 Level 4 well-trained, 3 Level 3 trained; age `19.2 ± 3.6 yr`; body mass `70.8 ± 7.9 kg`; baseline `VO2max = 69.5 ± 6.0` before MIT and `71.1 ± 6.5 mL/kg/min` before HIT) provides a stringent high-VO2max, short-block shock-microcycle test with **direct metabolic-cart measurements** during the interval sessions:

1. **MIT block** (7 days: 3 on, 1 rest, 3 on; 6 sessions of 70–72 min work @ `78.1 ± 4.4% VO2max`, `85.5% HRmax`, `2.9 ± 0.8 mmol/L` lactate) + **6 days active recovery**:
   - `VO2max`: `69.5 → 70.6 mL/kg/min` (`+1.1 ± 2.7 mL/kg/min`, `+1.6%`, $p = 0.06$, n.s.)
   - `PO4mmol`: `3.96 → 4.14 W/kg` (`+4.5 ± 4.5%`, $p < 0.01$; significantly greater than HIT, $p = 0.03$)
   - `PO15min`: `4.12 → 4.30 W/kg` (`+4.9 ± 8.7%`, $p < 0.01$)
2. **HIT block** (6 days: 3 on, 1 rest, 2 on; 5 sessions of 5 × 8.75 min of 30s/15s = `29.2 min` high-intensity work @ `90.0% HRmax`, `83.4% VO2max` session average, `10:39 ≥ 90% VO2max`, `7.5 ± 1.5 mmol/L` lactate) + **6 days active recovery**:
   - `VO2max`: `71.1 → 72.9 mL/kg/min` (`+1.7 ± 2.8 mL/kg/min`, `+2.5%`, $p < 0.01$)
   - `PO4mmol`: `4.07 → 4.15 W/kg` (`+2.1 ± 2.7%`, $p < 0.01$)
   - `PO15min`: `4.30 → 4.42 W/kg` (`+2.8 ± 5.3%`, $p = 0.05$)

### Key Mechanistic Diagnostics
- Directly tests **1-week concentrated shock-microcycle supercompensation** after 6 days of active recovery in `~70 mL/kg/min` cyclists (exposing whether `Q_mito` / `Overtraining_load` over-penalizes short HIT blocks).
- Tests **intensity specificity**: MIT produces significantly greater `PO4mmol` gains than HIT (`+4.5%` vs `+2.1%`, $p = 0.03$), while HIT drives a statistically significant `VO2max` gain (`+2.5%`, $p < 0.01$).
