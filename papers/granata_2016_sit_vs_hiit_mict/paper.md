# Granata et al. (2016) — Training Intensity Modulates Mitochondrial Respiration Independently of Mitochondrial Content (SIT vs. HIIT vs. STCT)

* **Authors:** Granata C, Oliveira RSF, Little JP, Renner K, Bishop DJ
* **Year:** 2016
* **Journal:** *The FASEB Journal*, 30(2), 959–970
* **DOI:** [10.1096/fj.15-276907](https://doi.org/10.1096/fj.15-276907) (PMID: `26572168`)

## Verbatim Abstract

> Exercise training has been associated with increased mitochondrial content and respiration. However, no study to date has compared in parallel how training at different intensities affects mitochondrial respiration and markers of mitochondrial biogenesis. Twenty-nine healthy men performed 4 wk (12 cycling sessions) of either sprint interval training [SIT; 4-10 × 30-s all-out bouts at ∼200% of peak power output (WPeak)], high-intensity interval training (HIIT; 4-7 × 4-min intervals at ∼90% WPeak), or sublactate threshold continuous training (STCT; 20-36 min at ∼65% WPeak). The STCT and HIIT groups were matched for total work. Resting biopsy samples (vastus lateralis) were obtained before and after training. The maximal mitochondrial respiration in permeabilized muscle fibers increased significantly only after SIT (25%). Similarly, the protein content of peroxisome proliferator-activated receptor γ coactivator (PGC)-1α, p53, and plant homeodomain finger-containing protein 20 (PHF20) increased only after SIT (60-90%). Conversely, citrate synthase activity, and the protein content of TFAM and subunits of the electron transport system complexes remained unchanged throughout. Our findings suggest that training intensity is an important factor that regulates training-induced changes in mitochondrial respiration and that there is an apparent dissociation between training-induced changes in mitochondrial respiration and mitochondrial content. Moreover, changes in the protein content of PGC-1α, p53, and PHF20 are more strongly associated with training-induced changes in mitochondrial respiration than mitochondrial content.

## Why This Paper Is Here: Positive Dissociation (`Q_mito` ↑ while `V_mito` Unchanged)

In 29 recreationally active men randomized to 4 weeks (3 sessions/wk) of **SIT**, **HIIT**, or **STCT**:
- **SIT** increased maximal permeabilized-fiber mitochondrial respiration by **+25%** (`1.25×`) while **citrate synthase (CS) and ETS subunit content remained unchanged** (`~1.00×`).
- Tests whether the model can produce an **upward** dissociation of intrinsic mitochondrial respiratory quality (`Q_mito > 1.0`) under low-volume all-out sprint intensity (currently `models/adaptation.ant` caps `Q_mito <= 1.0`, so upward `Q_mito` plasticity is not yet modeled).
