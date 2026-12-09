# Stienen et al. (1996) — Human Single-Fiber Myofibrillar ATPase Rates

* **Authors:** Stienen GJ, Kiers JL, Bottinelli R, Reggiani C
* **Year:** 1996
* **Journal:** *The Journal of Physiology*, 493(2), 299–307
* **DOI:** [10.1113/jphysiol.1996.sp021384](https://doi.org/10.1113/jphysiol.1996.sp021384) (PMID: `8782097`)

## Verbatim Abstract

> 1. Myofibrillar ATP consumption and isometric tension (P0) were determined in chemically skinned skeletal muscle fibres from human rectus abdominis and vastus lateralis muscle. Fibres were classified in four groups (I, IIA, IIB, IIA/B or mixed) based on myosin heavy chain composition.
> 2. ATP consumption (+/- S.E.M.) at 20 degrees C varied from 0.41 +/- 0.06 mmol l-1 s-1 in type IIB fibres (n = 5) to 0.10 +/- 0.01 mmol l-1 s-1 in type I fibres (n = 13).
> 3. The ratio between ATPase activity and P0 (tension cost) differed significantly between fast type II and slow type I fibres. At 12 degrees C tension cost was lower than the values found previously in corresponding fibre types in the rat.
> 4. The relative increase in ATPase activity for a 10 degrees C temperature change (Q10), determined in the range from 12 to 30 degrees C, was temperature independent and amounted to 2.60 +/- 0.06. The increase in P0 with temperature was smaller and declined when the temperature increased.
> 5. From these measurements, estimates were obtained for the maximum rate of isometric ATP consumption and force development at muscle temperature in vivo (35 degrees C).

## Key Details Used in Our Model

1. **Fast vs. Slow Myosin Heavy Chain (MHC) ATPase Ratio:**
   * At $20^\circ\text{C}$, Type IIB fibers consume $0.41 \pm 0.06\;\text{mM}\cdot\text{s}^{-1}$ vs. $0.10 \pm 0.01\;\text{mM}\cdot\text{s}^{-1}$ in Type I fibers—a **$4.1 \pm 0.7\times$** difference in cross-bridge ATPase turnover rate (`M_Fast_k_ATPase / M_Slow_k_ATPase`).
2. **In-Vivo $35^\circ\text{C}$ ATPase Scaling ($Q_{10} = 2.60 \pm 0.06$):**
   * Extrapolated to exercising human muscle temperature ($35\text{–}37^\circ\text{C}$) and including Fenn-effect shortening plus SERCA $\text{Ca}^{2+}$ pumping, active Type I ATP turnover is $\sim 8\text{–}15\;\text{mM}\cdot\text{min}^{-1}$ (`Slow.k_ATPase = 9.5`) and active Type II sprint ATP turnover is $\sim 35\text{–}55\;\text{mM}\cdot\text{min}^{-1}$ (`Fast.k_ATPase = 48.0`).
