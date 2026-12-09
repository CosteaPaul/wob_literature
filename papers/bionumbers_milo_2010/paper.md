# Milo et al. (2010) — BioNumbers: The Database of Key Numbers in Molecular and Cell Biology

* **Authors:** Milo R, Jorgensen P, Moran U, Weber G, Springer M
* **Year:** 2010
* **Journal:** *Nucleic Acids Research*, 38(Database issue), D750–D753
* **DOI:** [10.1093/nar/gkp889](https://doi.org/10.1093/nar/gkp889) (PMID: `19854939`, PMCID: `PMC2808940`)
* **Database Portal:** [https://bionumbers.hms.harvard.edu](https://bionumbers.hms.harvard.edu)

## Verbatim Abstract

> BioNumbers (http://www.bionumbers.hms.harvard.edu) is a database of key numbers in molecular and cell biology--the quantitative properties of biological systems of interest to computational, systems and molecular cell biologists. Contents of the database range from cell sizes to metabolite concentrations, from reaction rates to generation times, from genome sizes to the number of mitochondria in a cell. While always of importance to biologists, having numbers in hand is becoming increasingly critical for experimenting, modeling, and analyzing biological systems. BioNumbers was motivated by an appreciation of how long it can take to find even the simplest number in the vast biological literature. All numbers are taken directly from a literature source and that reference is provided with the number. BioNumbers is designed to be highly searchable and queries can be performed by keywords or browsed by menus. BioNumbers is a collaborative community platform where registered users can add content and make comments on existing data. All new entries and commentary are curated to maintain high quality. Here we describe the database characteristics and implementation, demonstrate its use, and discuss future directions for its development.

## Key BioNumbers Entries Used in Our Model

1. **Resting Cytosolic & Sarcoplasmic Reticulum $\text{Ca}^{2+}$ (`BNID 104051`, `BNID 111386`):**
   * Mammalian resting cytoplasmic free $[\text{Ca}^{2+}] \approx 30\text{–}100\;\text{nM}$ (`0.00005 mM`).
   * Sarcoplasmic reticulum (SR) $\text{Ca}^{2+}$ store concentration $\approx 1.0\text{–}2.5\;\text{mM}$ (`1.5 mM`).
   * Effective cycle-averaged RyR release (`k_ryr = 0.25`) and SERCA reuptake (`k_serca = 60.0`) rates yield $\sim 5\text{–}6\;\mu\text{M}$ tetanic cytosolic $[\text{Ca}^{2+}]$ at $u_{\text{drive}} = 1.0$, with $\text{P}_i$ inhibition constant `Ki_serca_Pi = 18.0 mM`.
2. **Resting Blood & Muscle Lactate Concentration (`BNID 104053`):**
   * Normal resting human arterial/venous blood and muscle interstitial lactate concentration is $0.8\text{–}1.5\;\text{mmol/L}$ (`1.0 mM`).
3. **Basal Skeletal Muscle ATP Turnover (`M_Slow_k_basal`, `M_Fast_k_basal`):**
   * Resting mammalian skeletal muscle basal ATPase turnover is $\sim 0.1\text{–}0.4\;\text{mM ATP/min}$ (`0.20 mM/min`), roughly $50\text{–}200\times$ lower than maximal contractile ATPase flux.
4. **Allosteric ADP Activation of Glycolysis (`M_Slow_Km_ADP_gly`, `M_Fast_Km_ADP_gly`):**
   * Phosphofructokinase / glycolytic flux turns on at cytosolic $[\text{ADP}] \approx 50\text{–}120\;\mu\text{M}$ (`0.07 mM`), higher than the mitochondrial $K_{m,\text{ADP}}$ ($25\;\mu\text{M}$) so oxidative phosphorylation dominates at low load.
5. **Autonomic Heart Rate On-Transient Time Constant (`H_tau_HR`) & Whole-Body $\dot{V}\text{O}_{2\max}$ (`VO2_max_cap`):**
   * Human exercise HR phase-II time constant $\tau_{\text{HR}} \approx 15\text{–}28\;\text{s}$ (`0.28 min`), and whole-body mitochondrial $\text{O}_2$ flux capacity `VO2_max_cap = 3.2`.
   * Rowing biomechanical segment power shares (`M_legs_MaxPower = 216 W` [48%], `M_lower_back_MaxPower = 99 W` [22%], `M_upper_back_MaxPower = 81 W` [18%], `M_arms_MaxPower = 54 W` [12%], Kleshnev 2016).
