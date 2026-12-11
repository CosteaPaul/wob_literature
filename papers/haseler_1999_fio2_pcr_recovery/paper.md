# Haseler, Hogan, & Richardson (1999) — $F_i\text{O}_2$ Perturbation of Muscle $\text{PCr}$ Recovery

* **Authors:** Haseler LJ, Hogan MC, Richardson RS
* **Year:** 1999
* **Journal:** *Journal of applied physiology (Bethesda, Md. : 1985)*, 86(6), 2013-8
* **DOI:** [10.1152/jappl.1999.86.6.2013](https://doi.org/10.1152/jappl.1999.86.6.2013) (PMID: `10368368`)

## Verbatim Abstract

> In skeletal muscle, phosphocreatine (PCr) recovery from submaximal exercise has become a reliable and accepted measure of muscle oxidative capacity. During exercise, O2 availability plays a role in determining maximal oxidative metabolism, but the relationship between O2 availability and oxidative metabolism measured by 31P-magnetic resonance spectroscopy (MRS) during recovery from exercise has never been studied. We used 31P-MRS to study exercising human gastrocnemius muscle under conditions of varied fractions of inspired O2 (FIO2) to test the hypothesis that varied O2 availability modulates PCr recovery from submaximal exercise. Six male subjects performed three bouts of 5-min steady-state submaximal plantar flexion exercise followed by 5 min of recovery in a 1.5-T magnet while breathing three different FIO2 concentrations (0.10, 0. 21, and 1.00). Under each FIO2 treatment, the PCr recovery time constants were significantly different, being longer in hypoxia [33. 5 +/- 4.1 s (SE)] and shorter in hyperoxia (20.0 +/- 1.8 s) than in normoxia (25.0 +/- 2.7 s) (P </= 0.05). End-exercise pH was not significantly different among the three treatments (7.08 +/- 0.01 for 0.10, 7.04 +/- 0.01 for 0.21, and 7.04 +/- 0.02 for 1.00). These results demonstrate that PCr recovery is significantly altered by FIO2 and suggest that, after submaximal exercise, PCr recovery, under normoxic conditions, is limited by O2 availability.

## Key Details Used in Our Model

1. **Isolated Mitochondrial Resynthesis During Passive Recovery (`u_drive = 0`):**
   * During passive recovery after 5 min of submaximal exercise (`u_drive = 0`), cross-bridge ATPase and glycolysis are silent, isolating pure mitochondrial $\text{PCr}$ resynthesis across inspired $\text{O}_2$ fractions ($F_i\text{O}_2 = 0.10,\;0.21,\;1.00$).
2. **Direct Constraint on Normoxic Tissue $\text{O}_2$ Saturation (`O2_sat_normox`):**
   * Hyperoxia ($100\%\;\text{O}_2$) shortens $\tau_{\text{PCr}}$ from $25.0 \pm 2.7\;\text{s}$ (normoxia) to $20.0 \pm 1.8\;\text{s}$, directly pinning normoxic cellular $\text{O}_2$ saturation at $20.0 / 25.0 = 0.80$ (`O2_sat_normox = 0.80`), while hypoxia ($10\%\;\text{O}_2$) lengthens $\tau_{\text{PCr}}$ to $33.5 \pm 4.1\;\text{s}$.
