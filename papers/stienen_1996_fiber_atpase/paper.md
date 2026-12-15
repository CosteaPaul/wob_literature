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

Table 2 (p. 304, ATP consumption column and footnote) estimates maximal
isometric myofibrillar turnover at 35 C, not total ATP consumption in vivo.
The authors extrapolated from 20 C using Q10 = 2.6 and corrected for
skinning-induced swelling (1.2 in diameter, 1.44 in area). Both corrections
are already included. Methods (p. 300) defines volume by fibre geometry.

At zero work and full drive, sample fresh fibre-specific myosin flux, excluding
pump and basal costs. Multiply mmol/L cell water/min by the model water
fraction and divide by 60 to obtain mmol/L fibre/s. The model has no explicit
temperature; treating the fresh state as 35 C is an assumption. Use I and
IIA to match the activation-share phenotypes. The paired model has no
separate IIA/B or IIB endpoint. Retain these rows for context only.

Screen at mean +/- 1.96 SEM conditional on those transfers. The derived
fast/slow ratio uses first-order independent SEM propagation; both volume
and common temperature corrections cancel. These are not participant CIs.
