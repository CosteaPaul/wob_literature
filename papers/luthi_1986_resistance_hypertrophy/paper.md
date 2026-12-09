# Lüthi et al. (1986) — Heavy-Resistance Myofibrillar Hypertrophy & Mitochondrial Volume Density Dilution

* **Authors:** Lüthi JM, Howald H, Claassen H, Rösler K, Vock P, Hoppeler H
* **Year:** 1986
* **Journal:** *International Journal of Sports Medicine*, 7(3), 123–127
* **DOI:** [10.1055/s-2008-1025748](https://doi.org/10.1055/s-2008-1025748) (PMID: `2942497`)

## Verbatim Abstract

> Muscle strength, muscle cross-sectional area, fiber size, fiber type distribution, capillarity, and mitochondrial volume were estimated before and after 6 weeks of heavy-resistance exercise. Isokinetic torque production of the knee extensor muscles increased by a total of 17.6%, mainly during the first half of the training period. The cross-sectional area of the vastus lateralis muscle increased by 8.4%, mainly during the second half of the training period. Morphometrically determined fiber size, fiber type distribution, and capillarity from biopsies of vastus lateralis did not change significantly with training. Likewise, the surface densities of inner and outer mitochondrial membranes as well as the volume density of myofibrils remained unchanged. In contrast, the volume density of mitochondria decreased by 9.6%. However, due to the increase in total muscle volume, the calculated absolute volume of mitochondria remained constant, whereas the absolute volume of myofibrils increased by 10%. It is concluded that strength training of short duration in previously untrained young male subjects does not change the ultrastructural composition of mitochondria and that the apparent dilution of mitochondria can quantitatively be accounted for by the increase in myofibrillar volume.

## Why This Paper Is Here: Myofibrillar CSA Hypertrophy & Mitochondrial Volume Dilution

Lüthi, Howald, Claassen, Rösler, Vock, and Hoppeler (1986) used the exact same CT + electron microscopy stereological pipeline as Hoppeler et al. (1985), but applied it to **6 weeks of heavy-resistance strength training** of the knee extensors:

1. **Myofibrillar Volume / Cross-Sectional Area Expansion (`A_CSA` $+8.4\%$ to $+10\%$ in 6 weeks):**
   * *Vastus lateralis* cross-sectional area increased by **$+8.4\%$** and absolute myofibrillar volume increased by **$+10.0\%$** in 6 weeks, increasing peak knee-extensor force/power capacity.
2. **Conservation of Absolute Mitochondrial Volume & Dilution of Mitochondrial Volume Density (`Vv_mito = V_mito / A_CSA`):**
   * Absolute mitochondrial volume remained constant ($1.00\times$), so the $+10\%$ expansion in myofibrillar volume **diluted mitochondrial volume density $V_V(\text{mt,f})$ by $-9.6\%$** ($1.00 / 1.101 = 0.908$, i.e. $-9.2\%$).
   * This directly validates our structural equation `N_mito := base_N_mito * (V_mito / A_CSA)` in `models/adaptation.ant` and `models/muscle.ant`: pure hypertrophy increases peak force/power (`MaxPower`) while diluting mitochondrial volume density unless paired with aerobic mitochondrial biogenesis.
