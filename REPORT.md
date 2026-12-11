# Model vs. Literature Empirical Scorecard

Evaluated against `wob-human-physiology` (`0.1.0`).

- **Total Papers:** `94`
- **Passing:** `81` (`5` newly resolved discrepancies)
- **Tracked Open Compression Targets:** `13`
- **Unexpected Regressions:** `0`
- Distributional checks are optional (`--distributional`); their results are not detailed here.
- Open-target status is paper-level and does not distinguish new failures within an already-open paper.

## 1. Literature Sources & Validation Status

| Paper | Citation | Study Quality | Human Verified | Status | Notes |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [`almquist_2021_elite_cyclists`](./papers/almquist_2021_elite_cyclists/paper.md) | Almquist NW, Ellefsen S, Sandbakk Ø, Rønnestad BR (2021), *Scandinavian Journal of Medicine & Science in Sports, 31(3), 529-541* | `standard` | ✅ | ✅ PASS |  |
| [`anderson_2024_untrained_ghrelin`](./papers/anderson_2024_untrained_ghrelin/paper.md) | Anderson KC, Mardian T, Stephenson B, Grammer EE, Stahl ME, Weeldreyer NR, Liu Z, Love KM, Kranz S, Allen JD, Weltman A (2024), *Journal of the Endocrine Society, 8(11), bvae165* | `standard` | ✅ | ✅ PASS |  |
| [`astorino_2014_sedentary_women_hit`](./papers/astorino_2014_sedentary_women_hit/paper.md) | Astorino TA, Schubert MM (2014), *PLoS One, 9(5), e97638* | `standard` | ✅ | ✅ PASS |  |
| [`ballard_2016_middleaged_active`](./papers/ballard_2016_middleaged_active/paper.md) | Ballard KD, Mazur SM, Taylor BA, Thompson PD (2016), *The Physician and Sportsmedicine, 44(1), 63-67* | `standard` | ✅ | ✅ PASS |  |
| [`baur_2019_endurance_cyclists`](./papers/baur_2019_endurance_cyclists/paper.md) | Baur DA, Toney HR, Saunders MJ, Baur KG, Luden ND, Womack CJ (2019), *European Journal of Applied Physiology, 119(11-12), 2599-2608* | `standard` | ✅ | ✅ PASS |  |
| [`begum_2000_older_master_athletes`](./papers/begum_2000_older_master_athletes/paper.md) | Begum S, Katzel LI (2000), *Journal of the American Geriatrics Society, 48(6), 647-650* | `standard` | ✅ | ✅ PASS |  |
| [`bellinger_2020_overreaching_oxidative`](./papers/bellinger_2020_overreaching_oxidative/paper.md) | Bellinger PM, Sabapathy S, Craven J, Arnold B, Minahan C (2020), *Medicine & Science in Sports & Exercise, 52(1), 77-85* | `standard` | ⏳ | 🎉 RESOLVED | Open Q_mito overreaching compression target (Bellinger 2020 FOR vs AF oxidative attenuation). |
| [`beneke_1996_mlss_domains`](./papers/beneke_1996_mlss_domains/paper.md) | Beneke R, von Duvillard SP (1996), *Medicine & Science in Sports & Exercise, 28(2), 241-246* | `standard` | ⏳ | ✅ PASS |  |
| [`bergman_1999_training_lactate_kinetics`](./papers/bergman_1999_training_lactate_kinetics/paper.md) | Bergman BC, Wolfel EE, Butterfield GE, Lopaschuk GD, Casazza GA, Horning MA, Brooks GA (1999), *Journal of applied physiology (Bethesda, Md. : 1985), 87(5), 1684-96* | `standard` | ⏳ | ✅ PASS |  |
| [`bionumbers_milo_2010`](./papers/bionumbers_milo_2010/paper.md) | Milo R, Jorgensen P, Moran U, Weber G, Springer M (2010), *Nucleic Acids Research, 38(Database issue), D750-D753* | `standard` | ⏳ | ✅ PASS |  |
| [`bogdanis_1995_sprint_recovery`](./papers/bogdanis_1995_sprint_recovery/paper.md) | Bogdanis GC, Nevill ME, Boobis LH, Lakomy HK, Nevill AM (1995), *The Journal of Physiology, 482(2), 467-480* | `standard` | ⏳ | ✅ PASS |  |
| [`botella_2025_mict_vs_sit_individual`](./papers/botella_2025_mict_vs_sit_individual/paper.md) | Botella J, Parr E, Caruana NJ, Omi V, Kuang J, Garrett A, Lazarou M, Stroud DA, Bishop DJ (2025), *Nature Communications, 16, 10841* | `low` | ✅ | ✅ PASS |  |
| [`brooks_2018_lactate_shuttle`](./papers/brooks_2018_lactate_shuttle/paper.md) | Brooks GA (2018), *Cell Metabolism, 27(4), 757-785* | `standard` | ⏳ | ✅ PASS |  |
| [`broome_2022_middleaged_untrained`](./papers/broome_2022_middleaged_untrained/paper.md) | Broome SC, Pham T, Braakhuis AJ, Narang R, Wang HW, Hickey AJR, Mitchell CJ, Merry TL (2022), *Redox Biology, 53, 102341* | `standard` | ✅ | ✅ PASS |  |
| [`buga_2022_welltrained_runners`](./papers/buga_2022_welltrained_runners/paper.md) | Buga A, Welton GL, Scott KE, Atwell AD, Haley SJ, Esbenshade NJ, Abraham J, Buxton JD, Ault DL, Raabe AS, Noakes TD, Hyde PN, Volek JS, Prins PJ (2022), *Nutrients, 14(6), 1135* | `standard` | ✅ | ✅ PASS |  |
| [`burr_2019_middleaged_hict`](./papers/burr_2019_middleaged_hict/paper.md) | Burr JF, Beck JL, Durocher JJ (2019), *Journal of Sport and Health Science, 8(4), 370-375* | `standard` | ✅ | ✅ PASS |  |
| [`cardinale_2021_elite_intensified`](./papers/cardinale_2021_elite_intensified/paper.md) | Cardinale DA, Gejl KD, Petersen KG, Nielsen J, Ørtenblad N, Larsen FJ (2021), *Journal of Applied Physiology, 131(1), 388-400* | `standard` | ⏳ | 🎯 OPEN TARGET | cardinale_2021_mito_content_vs_respiration_decoupling; Open Q_mito supercompensation / intensified HIIT compression target (Cardinale 2021). |
| [`casey_1996_creatine_sprint_atp`](./papers/casey_1996_creatine_sprint_atp/paper.md) | Casey A, Constantin-Teodosiu D, Howell S, Hultman E, Greenhaff PL (1996), *The American journal of physiology, 271(1 Pt 1), E31-7* | `standard` | ⏳ | ✅ PASS |  |
| [`cerezuela_2018_welltrained_runners`](./papers/cerezuela_2018_welltrained_runners/paper.md) | Cerezuela-Espejo V, Courel-Ibáñez J, Morán-Navarro R, Martínez-Cava A, Pallarés JG (2018), *Frontiers in Physiology, 9, 1320* | `standard` | ✅ | ✅ PASS |  |
| [`coyle_1988_fiber_type_lactate_step`](./papers/coyle_1988_fiber_type_lactate_step/paper.md) | Coyle EF, Coggan AR, Hopper MK, Walters TJ (1988), *Journal of applied physiology (Bethesda, Md. : 1985), 64(6), 2622-30* | `standard` | ⏳ | ✅ PASS |  |
| [`dai_2025_elite_rowers`](./papers/dai_2025_elite_rowers/paper.md) | Dai X, Yan J, Bi X (2025), *Scientific Reports, 15(1), 44923* | `standard` | ✅ | ✅ PASS |  |
| [`decroix_2017_welltrained_cyclists`](./papers/decroix_2017_welltrained_cyclists/paper.md) | Decroix L, Tonoli C, Soares DD, Descat A, Drittij-Reijnders MJ, Weseler AR, Bast A, Stahl W, Heyman E, Meeusen R (2017), *Journal of the International Society of Sports Nutrition, 14, 28* | `standard` | ✅ | ✅ PASS |  |
| [`delcoso_2009_endurance_cyclists`](./papers/delcoso_2009_endurance_cyclists/paper.md) | Del Coso J, Estevez E, Mora-Rodriguez R (2009), *Medicine & Science in Sports & Exercise, 41(1), 164-173* | `standard` | ✅ | ✅ PASS |  |
| [`dohlmann_2018_hit_intrinsic_mito`](./papers/dohlmann_2018_hit_intrinsic_mito/paper.md) | Dohlmann TL, Hindsø M, Dela F, Helge JW, Larsen S (2018), *Physiological Reports, 6(18), e13857* | `standard` | ⏳ | 🎉 RESOLVED | Deterministic point checks and the structural Q_mito >= 0.95 check pass, but the distributional Monte Carlo check (contained_mass >= 0.85) f |
| [`edvardsen_2011_fit_women`](./papers/edvardsen_2011_fit_women/paper.md) | Edvardsen E, Ingjer F, Bø K (2011), *Journal of Strength and Conditioning Research, 25(12), 3479-3485* | `standard` | ✅ | ✅ PASS |  |
| [`filipas_2022_pyramidal_vs_polarized`](./papers/filipas_2022_pyramidal_vs_polarized/paper.md) | Filipas L, Bonato M, Gallo G, Codella R (2022), *Scandinavian Journal of Medicine & Science in Sports, 32(3), 498-511* | `standard` | ⏳ | 🎯 OPEN TARGET | pyr_to_pol_beats_constant_and_reverse, pol_plateaus_while_pyr_to_pol_surges_second_half; All 10 absolute arm outcomes fall within their empi |
| [`flockhart_2021_excessive_hiit`](./papers/flockhart_2021_excessive_hiit/paper.md) | Flockhart M, Nilsson LC, Tais S, Ekblom B, Apró W, Larsen FJ (2021), *Cell Metabolism, 33(5), 957-970.e6* | `standard` | ⏳ | ✅ PASS |  |
| [`friedmann_2007_endurance_runners`](./papers/friedmann_2007_endurance_runners/paper.md) | Friedmann B, Frese F, Menold E, Bärtsch P (2007), *European Journal of Applied Physiology, 101(1), 67-73* | `standard` | ✅ | ✅ PASS |  |
| [`gertz_1988_myocardial_lactate_exercise`](./papers/gertz_1988_myocardial_lactate_exercise/paper.md) | Gertz EW, Wisneski JA, Stanley WC, Neese RA (1988), *The Journal of Clinical Investigation, 82(6), 2017-2025* | `standard` | ⏳ | ✅ PASS |  |
| [`granata_2016_sit_vs_hiit_mict`](./papers/granata_2016_sit_vs_hiit_mict/paper.md) | Granata C, Oliveira RSF, Little JP, Renner K, Bishop DJ (2016), *The FASEB Journal, 30(2), 959-970* | `standard` | ⏳ | 🎯 OPEN TARGET | granata_2016_sit_upward_q_mito_dissociation; Open Q_mito vs V_mito mass-specific vs mitochondrial-specific respiration target (Granata 2016) |
| [`granata_2016_volume_phases`](./papers/granata_2016_volume_phases/paper.md) | Granata C, Oliveira RSF, Little JP, Renner K, Bishop DJ (2016), *The FASEB Journal, 30(10), 3413-3423* | `low` | ✅ | ✅ PASS |  |
| [`gunnarsson_2019_trained_sprints`](./papers/gunnarsson_2019_trained_sprints/paper.md) | Gunnarsson TP, Brandt N, Fiorenza M, Hostrup M, Pilegaard H, Bangsbo J (2019), *Physiological Reports, 7(4), e13976* | `standard` | ⏳ | ✅ PASS |  |
| [`halestrap_2000_mct4_efflux`](./papers/halestrap_2000_mct4_efflux/paper.md) | Manning Fox JE, Meredith D, Halestrap AP (2000), *The Journal of physiology, 529 Pt 2(Pt 2), 285-93* | `standard` | ⏳ | ✅ PASS |  |
| [`haseler_1999_fio2_pcr_recovery`](./papers/haseler_1999_fio2_pcr_recovery/paper.md) | Haseler LJ, Hogan MC, Richardson RS (1999), *Journal of applied physiology (Bethesda, Md. : 1985), 86(6), 2013-8* | `standard` | ⏳ | ✅ PASS |  |
| [`hausswirth_2014_overreaching_sleep`](./papers/hausswirth_2014_overreaching_sleep/paper.md) | Hausswirth C, Louis J, Aubry A, Bonnet G, Duffield R, Le Meur Y (2014), *Medicine & Science in Sports & Exercise, 46(5), 1036-1045* | `standard` | ⏳ | ✅ PASS |  |
| [`heinonen_2026_recreational_cardiac_gu`](./papers/heinonen_2026_recreational_cardiac_gu/paper.md) | Heinonen I, Kalliokoski KK, Born DP, Sperlich B, Laaksonen MS (2026), *International Journal of Sports Physiology and Performance, 21(3), 492-496* | `standard` | ✅ | ✅ PASS |  |
| [`henriksson_1977_mito_timecourse`](./papers/henriksson_1977_mito_timecourse/paper.md) | Henriksson J, Reitman JS (1977), *Acta Physiologica Scandinavica, 99(1), 91-97* | `standard` | ⏳ | ✅ PASS |  |
| [`herbert_2021_older_sedentary_vs_lex`](./papers/herbert_2021_older_sedentary_vs_lex/paper.md) | Herbert P, Hayes LD, Beaumont AJ, Grace FM, Sculthorpe NF (2021), *Experimental Gerontology, 150, 111373* | `standard` | ✅ | ✅ PASS |  |
| [`hickson_1980_concurrent_interference`](./papers/hickson_1980_concurrent_interference/paper.md) | Hickson RC (1980), *European Journal of Applied Physiology and Occupational Physiology, 45(2-3), 255-263* | `standard` | ⏳ | ✅ PASS |  |
| [`hoppeler_1985_mito_morphometry`](./papers/hoppeler_1985_mito_morphometry/paper.md) | Hoppeler H, Howald H, Conley K, Lindstedt SL, Claassen H, Vock P, Weibel ER (1985), *Journal of Applied Physiology, 59(2), 320-327* | `standard` | ⏳ | ✅ PASS |  |
| [`howald_1985_fiber_ultrastructure`](./papers/howald_1985_fiber_ultrastructure/paper.md) | Howald H, Hoppeler H, Claassen H, Mathieu O, Straub R (1985), *Pflugers Archiv: European Journal of Physiology, 403(4), 369-376* | `standard` | ⏳ | ✅ PASS |  |
| [`howe_2016_endurance_women`](./papers/howe_2016_endurance_women/paper.md) | Howe SM, Hand TM, Larson-Meyer DE, Austin KJ, Alexander BM, Manore MM (2016), *Nutrients, 8(4), 223* | `standard` | ✅ | ✅ PASS |  |
| [`iversen_2025_taekwondo_national`](./papers/iversen_2025_taekwondo_national/paper.md) | Iversen VV, Hafstad AB, Falco C, Kristoffersen M (2025), *Frontiers in Physiology, 16, 1661237* | `standard` | ✅ | ✅ PASS |  |
| [`jacobs_2013_mito_quality_tiers`](./papers/jacobs_2013_mito_quality_tiers/paper.md) | Jacobs RA, Lundby C (2013), *Journal of Applied Physiology, 114(3), 344-350* | `standard` | ⏳ | 🎉 RESOLVED | Open chronic intrinsic mitochondrial quality (Q_mito > 1.0 in elite vs active) target (Jacobs 2013). |
| [`jeneson_1996_adp_cooperativity`](./papers/jeneson_1996_adp_cooperativity/paper.md) | Jeneson JA, Wiseman RW, Westerhoff HV, Kushmerick MJ (1996), *The Journal of biological chemistry, 271(45), 27995-8* | `standard` | ⏳ | ✅ PASS |  |
| [`jeppesen_2006_mito_myopathy_training`](./papers/jeppesen_2006_mito_myopathy_training/paper.md) | Jeppesen TD, Schwartz M, Olsen DB, Wibrand F, Krag T, Dunø M, Hauerslev S, Vissing J (2006), *Brain, 129(Pt 12), 3402-3412* | `standard` | ⏳ | 🎉 RESOLVED | Open clinical mtDNA myopathy baseline Q_mito << 1.0 compression target (Jeppesen 2006). |
| [`jin_2025_welltrained_runners`](./papers/jin_2025_welltrained_runners/paper.md) | Jin K, Cai M, Zhang Y, Wu B, Yang Y (2025), *Frontiers in Physiology, 16, 1536287* | `standard` | ✅ | ✅ PASS |  |
| [`jones_2008_31p_mrs_critical_power`](./papers/jones_2008_31p_mrs_critical_power/paper.md) | Jones AM, Wilkerson DP, DiMenna F, Fulford J, Poole DC (2008), *American journal of physiology. Regulatory, integrative and comparative physiology, 294(2), R585-93* | `standard` | ⏳ | ✅ PASS |  |
| [`jones_2020_recreational_hiit`](./papers/jones_2020_recreational_hiit/paper.md) | Jones L, Stork MJ, Oliver LS (2020), *Journal of Sports Sciences, 38(24), 2803-2810* | `standard` | ✅ | ✅ PASS |  |
| [`jozkow_2019_middleaged_marathoners`](./papers/jozkow_2019_middleaged_marathoners/paper.md) | Jóźków P, Koźlenia D, Zawadzka K, Konefał M, Chmura P, Młynarska K, Kosowski M, Mędraś M, Chmura J, Ponikowski P, Daroszewski J (2019), *Journal of Physiological Sciences, 69(1), 79-84* | `standard` | ✅ | ✅ PASS |  |
| [`kemp_2007_31p_mrs`](./papers/kemp_2007_31p_mrs/paper.md) | Kemp GJ, Meyerspeer M, Moser E (2007), *NMR in Biomedicine, 20(6), 555-565* | `standard` | ⏳ | ✅ PASS |  |
| [`killer_2017_intensified_sleep`](./papers/killer_2017_intensified_sleep/paper.md) | Killer SC, Svendsen IS, Jeukendrup AE, Gleeson M (2017), *Journal of Sports Sciences, 35(14), 1402-1410* | `standard` | ⏳ | ✅ PASS |  |
| [`liao_2019_welltrained_triathletes`](./papers/liao_2019_welltrained_triathletes/paper.md) | Liao YH, Mündel T, Yang YT, Wei CC, Tsai SC (2019), *Journal of Sports Sciences, 37(16), 1805-1815* | `standard` | ✅ | ✅ PASS |  |
| [`luthi_1986_resistance_hypertrophy`](./papers/luthi_1986_resistance_hypertrophy/paper.md) | Luthi JM, Howald H, Claassen H, Rosler K, Vock P, Hoppeler H (1986), *International Journal of Sports Medicine, 7(3), 123-127* | `standard` | ⏳ | ✅ PASS |  |
| [`macinnis_2019_trained_cyclists`](./papers/macinnis_2019_trained_cyclists/paper.md) | MacInnis MJ, Thomas ACQ, Phillips SM (2019), *International Journal of Sports Physiology and Performance, 14(1), 38-45* | `standard` | ✅ | ✅ PASS |  |
| [`mannion_1997_erector_spinae`](./papers/mannion_1997_erector_spinae/paper.md) | Mannion AF, Weber BR, Dvorak J, Grob D, Muntener M (1997), *Journal of Orthopaedic Research, 15(6), 881-887* | `standard` | ⏳ | ✅ PASS |  |
| [`mcmahon_2019_elite_female_hockey`](./papers/mcmahon_2019_elite_female_hockey/paper.md) | McMahon GE, Kennedy RA (2019), *Journal of Strength and Conditioning Research, 33(11), 3114-3122* | `standard` | ✅ | ✅ PASS |  |
| [`moesgaard_2026_individual_hypertrophy`](./papers/moesgaard_2026_individual_hypertrophy/paper.md) | Moesgaard L, Moreno-Justicia R, Schmalbruch J, Jessen S, Stocks B, Andersen NR, Nielsen JJ, Yonamine CY, Treebak JT, Bangsbo J, Prats C, Sylow L, Deshmukh AS, Hostrup M (2026), *Nature Communications, 17, 10445* | `standard` | ✅ | 🎉 RESOLVED | Deterministic point checks (mhc1_slow_csa_8wk_fold, mhc2_fast_csa_8wk_fold), structural checks, all 7 pre-intervention stratum prior PIT KS  |
| [`morrison_2025_sex_vo2max`](./papers/morrison_2025_sex_vo2max/paper.md) | Morrison BN, Mittermaier PM, Lester GR, Bodner ME, Cote AT (2025), *Echo Research and Practice, 12(1), 2* | `standard` | ✅ | ✅ PASS |  |
| [`oncel_2026_elite_runners`](./papers/oncel_2026_elite_runners/paper.md) | Öncel HU, Siegler J, Özkan A, Oğul O, Yalçın M, Karabulut Ş, Gülmez R, Shahidi SH (2026), *Genes, 17(9), 1133* | `standard` | ✅ | ✅ PASS |  |
| [`parcell_2004_endurance_cyclists`](./papers/parcell_2004_endurance_cyclists/paper.md) | Parcell AC, Smith JM, Schulthies SS, Myrer JW, Fellingham G (2004), *International Journal of Sport Nutrition and Exercise Metabolism, 14(2), 236-242* | `standard` | ✅ | ✅ PASS |  |
| [`pataky_2025_hiit_vs_rt_individual`](./papers/pataky_2025_hiit_vs_rt_individual/paper.md) | Pataky MW, Heppelmann CJ, Sevits KJ, Asokan AK, Kumar AP, Klaus KA, Dasari S, Kunz HE, Strub MD, Robinson MM, Coon JJ, Lanza IR, Adams CM, Nair KS (2025), *Nature Communications, 16, 4832* | `low` | ✅ | ✅ PASS |  |
| [`paulsen_2014_antioxidants_mito`](./papers/paulsen_2014_antioxidants_mito/paper.md) | Paulsen G, Cumming KT, Holden G, Hallén J, Rønnestad BR, Sveen O, Skaug A, Paur I, Bastani NE, Østgaard HN, Buer C, Midttun M, Freuchen F, Wiig H, Ulseth ET, Garthe I, Blomhoff R, Benestad HB, Raastad T (2014), *The Journal of Physiology, 592(8), 1887-1901* | `standard` | ⏳ | ✅ PASS |  |
| [`pontzer_2019_sustained_metabolic_scope`](./papers/pontzer_2019_sustained_metabolic_scope/paper.md) | Thurber C, Dugas LR, Ocobock C, Carlson B, Speakman JR, Pontzer H (2019), *Science Advances, 5(6), eaaw0341* | `standard` | ✅ | ✅ PASS |  |
| [`romarate_2025_endurance_cyclists`](./papers/romarate_2025_endurance_cyclists/paper.md) | Romarate A, Pinedo-Jauregi A, Feldmann A, Viribay A, Santos-Concejero J (2025), *European Journal of Sport Science, 25(8), e70025* | `standard` | ✅ | ✅ PASS |  |
| [`ronnestad_2025_mit_vs_hit_block`](./papers/ronnestad_2025_mit_vs_hit_block/paper.md) | Rønnestad BR, Odden IU, Solum KS, Rustaden AM, Hamarsland H, Hammarström D, Nygaard H, Mølmen KS (2025), *European Journal of Sport Science, 25(11), e70067* | `standard` | ⏳ | 🎯 OPEN TARGET | mit_beats_hit_on_po4mmol_and_both_improve; Blind out-of-sample test exposes two open targets: (1) 5 HIT sessions in 6 d + 6 d active recover |
| [`sagat_2023_older_adults`](./papers/sagat_2023_older_adults/paper.md) | Šagát P, Kalčik Z, Bartik P, Šiška Ľ, Štefan L (2023), *Journal of Clinical Medicine, 12(13), 4476* | `standard` | ✅ | ✅ PASS |  |
| [`sahlin_1987_step_phosphates_lactate`](./papers/sahlin_1987_step_phosphates_lactate/paper.md) | Sahlin K, Katz A, Henriksson J (1987), *The Biochemical journal, 245(2), 551-556* | `standard` | ⏳ | 🎯 OPEN TARGET | Two empirical discrepancies against Sahlin et al. (1987) Table 1 & Table 2 (n=10, converted from mmol/kg dry wt via 3.0 L intracellular wate |
| [`saner_2020_sleep_restriction_myops`](./papers/saner_2020_sleep_restriction_myops/paper.md) | Saner NJ, Lee MJ, Pitchford NW, Kuang J, Roach GD, Garnham A, Stokes T, Phillips SM, Bishop DJ, Bartlett JD (2020), *The Journal of Physiology, 598(8), 1523-1536* | `standard` | ⏳ | 🎯 OPEN TARGET | AssertionError: Model does not expose the integrated myofibrillar protein synthesis rate (MyoPS_fsr, %/day); Sleep opportunity (sleep_opport |
| [`saner_2021_sleep_restriction_mito`](./papers/saner_2021_sleep_restriction_mito/paper.md) | Saner NJ, Lee MJ, Kuang J, Pitchford NW, Roach GD, Garnham A, Genders AJ, Stokes T, Schroder EA, Huo Z, Esser KA, Phillips SM, Bishop DJ, Bartlett JD (2021), *Molecular Metabolism, 43, 101110* | `standard` | ⏳ | 🎯 OPEN TARGET | saner_2021_sr_impairs_q_mito_and_hiie_rescues; Sleep opportunity (sleep_opportunity_h) is wired into adaptation.ant, but the model does not  |
| [`schiaffino_2011_fiber_types`](./papers/schiaffino_2011_fiber_types/paper.md) | Schiaffino S, Reggiani C (2011), *Physiological Reviews, 91(4), 1447-1531* | `standard` | ⏳ | ✅ PASS |  |
| [`schipper_2025_recreational_endurance`](./papers/schipper_2025_recreational_endurance/paper.md) | de Lima Schipper L, da Silva IM, Marmett B, Teixeira PC, de Lira FS, Dorneles GP, Romão PRT (2025), *Cytokine, 193, 156982* | `standard` | ✅ | ✅ PASS |  |
| [`schwerzmann_1989_mito_oxidative_capacity`](./papers/schwerzmann_1989_mito_oxidative_capacity/paper.md) | Schwerzmann K, Hoppeler H, Kayar SR, Weibel ER (1989), *Proceedings of the National Academy of Sciences (PNAS), 86(5), 1583-1587* | `standard` | ⏳ | ✅ PASS |  |
| [`schytz_2024_cristae_invariance`](./papers/schytz_2024_cristae_invariance/paper.md) | Schytz CT, Ortenblad N, Lundby AM, Jacobs RA, Nielsen J, Lundby C (2024), *The Journal of Physiology, 602(1), 129-151* | `standard` | ⏳ | ✅ PASS |  |
| [`scribbans_2014_recreational_lvhit`](./papers/scribbans_2014_recreational_lvhit/paper.md) | Scribbans TD, Edgett BA, Vorobej K, Mitchell AS, Joanisse SD, Matusiak JB, Parise G, Quadrilatero J, Gurd BJ (2014), *PLoS One, 9(6), e98119* | `standard` | ✅ | 🎯 OPEN TARGET | lvhit_4min_increases_vo2_mito_and_capillaries; Under the verified 6-wk 4-min LV-HIT protocol (23 sessions: 8x20s at ~170% VO2peak with 10s u |
| [`seaborne_2018_individual_retraining`](./papers/seaborne_2018_individual_retraining/paper.md) | Seaborne RA, Strauss J, Cocks M, Shepherd S, O'Brien TD, van Someren KA, Bell PG, Murgatroyd C, Morton JP, Stewart CE, Sharples AP (2018), *Scientific Data, 5, 180213* | `trash` | ✅ | 🎯 OPEN TARGET | With honest unpadded paired 95% CIs (mean +/- 1.96 SE) from Table 2 individual trajectories, the current adaptation model over-predicts leg  |
| [`sjogaard_1982_muscle_fluid_spaces`](./papers/sjogaard_1982_muscle_fluid_spaces/paper.md) | Sjøgaard G, Saltin B (1982), *The American journal of physiology, 243(3), R271-80* | `standard` | ⏳ | ✅ PASS |  |
| [`skarbalius_2026_female_handball`](./papers/skarbalius_2026_female_handball/paper.md) | Skarbalius A (2026), *Sports (Basel), 14(10), 469* | `standard` | ✅ | 🎯 OPEN TARGET | AssertionError: vo2max_rel_stratum_prior: pooled mean 40.33 outside [40.93, 55.09]; Pooled VO2max_rel prior mean (40.33 mL/kg/min for F, you |
| [`skein_2011_sleep_deprivation_glycogen`](./papers/skein_2011_sleep_deprivation_glycogen/paper.md) | Skein M, Duffield R, Edge J, Short MJ, Mündel T (2011), *Medicine & Science in Sports & Exercise, 43(7), 1301-1311* | `standard` | ⏳ | 🎯 OPEN TARGET | skein_2011_sleep_deprivation_impairs_day2_glycogen; The model does not couple sleep deprivation to glycogen resynthesis. Running currently f |
| [`spahiu_2026_recreational_supine_vo2peak`](./papers/spahiu_2026_recreational_supine_vo2peak/paper.md) | Spahiu F, Lampkemeyer M, Ottlik M, Hagemann M, Helbig LC, Stöhr EJ (2026), *Acta Physiologica, 242(12), e70331* | `standard` | ✅ | ✅ PASS |  |
| [`steele_2021_sedentary_vs_trained`](./papers/steele_2021_sedentary_vs_trained/paper.md) | Steele CN, Baugh ME, Griffin LE, Neilson AP, Davy BM, Hulver MW, Davy KP (2021), *Physiological Reports, 9(16), e14970* | `standard` | ✅ | ✅ PASS |  |
| [`stienen_1996_fiber_atpase`](./papers/stienen_1996_fiber_atpase/paper.md) | Stienen GJ, Kiers JL, Bottinelli R, Reggiani C (1996), *The Journal of Physiology, 493(2), 299-307* | `standard` | ⏳ | ✅ PASS |  |
| [`stockhausen_1997_step_duration_lactate`](./papers/stockhausen_1997_step_duration_lactate/paper.md) | Stockhausen W, Grathwohl D, Bürklin C, Spranz P, Keul J (1997), *European journal of applied physiology and occupational physiology, 76(4), 295-301* | `standard` | ⏳ | ✅ PASS |  |
| [`stoggl_2014_polarized_vs_threshold`](./papers/stoggl_2014_polarized_vs_threshold/paper.md) | Stöggl T, Sperlich B (2014), *Frontiers in Physiology, 5, 33* | `standard` | ⏳ | 🎯 OPEN TARGET | All 8 absolute arm point predictions (POL, HIIT, THR, HVT VO2peak and V/P4) fall inside the empirical 95% population spreads (mean +/- 1.96  |
| [`sunderland_2011_trained_cyclists`](./papers/sunderland_2011_trained_cyclists/paper.md) | Sunderland KL, Greer F, Morales J (2011), *Journal of Strength and Conditioning Research, 25(3), 833-837* | `standard` | ✅ | ✅ PASS |  |
| [`sylta_2016_hit_periodization`](./papers/sylta_2016_hit_periodization/paper.md) | Sylta Ø, Tønnessen E, Hammarström D, Danielsen J, Skovereng K, Ravn T, Rønnestad BR, Sandbakk Ø, Seiler S (2016), *Medicine & Science in Sports & Exercise, 48(11), 2165-2174* | `standard` | ⏳ | ✅ PASS |  |
| [`thum_2017_recreational_hiit`](./papers/thum_2017_recreational_hiit/paper.md) | Thum JS, Parsons G, Whittle T, Astorino TA (2017), *PLoS One, 12(1), e0166299* | `standard` | ✅ | ✅ PASS |  |
| [`timmons_1998_dca_pdh_activation`](./papers/timmons_1998_dca_pdh_activation/paper.md) | Timmons JA, Gustafsson T, Sundberg CJ, Jansson E, Hultman E, Kaijser L, Chwalbinska-Moneta J, Constantin-Teodosiu D, Macdonald IA, Greenhaff PL (1998), *The Journal of clinical investigation, 101(1), 79-85* | `standard` | ⏳ | ✅ PASS |  |
| [`vancutsem_2019_endurance_athletes`](./papers/vancutsem_2019_endurance_athletes/paper.md) | Van Cutsem J, Roelands B, De Pauw K, Meeusen R, Marcora S (2019), *Physiology & Behavior, 202, 36-44* | `standard` | ✅ | ✅ PASS |  |
| [`vasquez_2021_welltrained_cyclists`](./papers/vasquez_2021_welltrained_cyclists/paper.md) | Vasquez-Bonilla AA, Rojas-Valverde D, González-Custodio A, Timón R, Olcina G (2021), *Journal of Clinical Medicine, 10(21), 4879* | `standard` | ✅ | ✅ PASS |  |
| [`venckunas_2019_untrained_vs_cyclists`](./papers/venckunas_2019_untrained_vs_cyclists/paper.md) | Venckunas T, Krusnauskas R, Snieckus A, Eimantas N, Baranauskiene N, Skurvydas A, Brazaitis M, Kamandulis S (2019), *European Journal of Applied Physiology, 119(8), 1725-1733* | `standard` | ✅ | ✅ PASS |  |
| [`wilmore_2001_heritage_hr_bp`](./papers/wilmore_2001_heritage_hr_bp/paper.md) | Wilmore JH, Stanforth PR, Gagnon J, Rice T, Mandel S, Leon AS, Rao DC, Skinner JS, Bouchard C (2001), *Medicine & Science in Sports & Exercise, 33(1), 107-116* | `standard` | ⏳ | ✅ PASS |  |
| [`wood_2016_masters_vs_active`](./papers/wood_2016_masters_vs_active/paper.md) | Wood KN, Nikolov R, Shoemaker JK (2016), *Frontiers in Aging Neuroscience, 8, 155* | `standard` | ✅ | ✅ PASS |  |
| [`yeo_2008_train_low_glycogen`](./papers/yeo_2008_train_low_glycogen/paper.md) | Yeo WK, Paton CD, Garnham AP, Burke LM, Carey AL, Hawley JA (2008), *Journal of Applied Physiology, 105(5), 1462-1470* | `standard` | ⏳ | 🎯 OPEN TARGET | yeo_2008_train_low_enhances_mito_biogenesis; models/adaptation.ant couples low Glycogen only to punitive Overtraining_load and lacks the pos |

## 2. Parameter & Cohort Interval Checks

| Paper | Model Parameter | Model Value | Reported (± SE) | Pass Interval | Unit | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `almquist_2021_elite_cyclists` | `Prior(VO2max_rel, M, elite)` | `73.64` | `73.4` | `[65.56, 81.24]` | mL/kg/min | ✅ |
| `anderson_2024_untrained_ghrelin` | `Prior(VO2max_rel, M, untrained)` | `40.18` | `36.3` | `[23.76, 48.84]` | mL/kg/min | ✅ |
| `astorino_2014_sedentary_women_hit` | `Prior(VO2max_rel, F, young_adult, sedentary)` | `29.27` | `30.0` | `[20.4, 39.6]` | mL/kg/min | ✅ |
| `ballard_2016_middleaged_active` | `Prior(VO2max_rel, all, middle_aged, recreationally_active)` | `39.57` | `43.1 ± 1.124` | `[25.1, 61.1]` | mL/kg/min | ✅ |
| `baur_2019_endurance_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `62.16` | `55.5 ± 1.2` | `[37.5, 73.5]` | mL/kg/min | ✅ |
| `begum_2000_older_master_athletes` | `Prior(VO2max_rel, M, older_adult, endurance_trained)` | `45.72` | `50.0 ± 1.581` | `[32.0, 68.0]` | mL/kg/min | ✅ |
| `bellinger_2020_overreaching_oxidative` | `Dynamic(adaptation.ant): Bellinger_AF_HVTr_over_NormTr_legs_AeroCap` | `1.056` | `1.151 ± 0.03` | `[1.05, 1.25]` | fold_change | ✅ |
| `bellinger_2020_overreaching_oxidative` | `Dynamic(adaptation.ant): Bellinger_FOR_HVTr_over_NormTr_legs_AeroCap` | `1.038` | `1.0 ± 0.05` | `[0.75, 1.05]` | fold_change | ✅ |
| `beneke_1996_mlss_domains` | `M_MaxPower` | `450` | `416.8 ± 46.2` | `[360.0, 480.0]` | W | ✅ |
| `beneke_1996_mlss_domains` | `Km_sys_lac` | `4` | `3.5 ± 0.6` | `[2.5, 5.5]` | mmol/L | ✅ |
| `beneke_1996_mlss_domains` | `H_HR_max` | `194` | `194.0 ± 6.0` | `[182.0, 205.0]` | bpm | ✅ |
| `beneke_1996_mlss_domains` | `H_HR_rest` | `60` | `60.0 ± 6.0` | `[45.0, 72.0]` | bpm | ✅ |
| `bergman_1999_training_lactate_kinetics` | `Dynamic: % drop in [B_lactate] post-training at same absolute 65% pre-VO2peak power` | `65.53` | `41.0 ± 8.0` | `[25.0, 68.0]` | % | ✅ |
| `bergman_1999_training_lactate_kinetics` | `Dynamic: % drop in [B_lactate] post-training at 65% post-VO2peak power` | `18.82` | `21.0 ± 6.0` | `[8.0, 38.0]` | % | ✅ |
| `bionumbers_milo_2010` | `[M_Slow_Ca]` | `5e-05` | `5e-05 ± 2e-05` | `[2e-05, 0.00015]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `[M_Fast_Ca]` | `5e-05` | `5e-05 ± 2e-05` | `[2e-05, 0.00015]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `[M_Slow_Ca_SR]` | `1.5` | `1.5 ± 0.4` | `[0.8, 3.0]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `[M_Fast_Ca_SR]` | `1.5` | `1.5 ± 0.4` | `[0.8, 3.0]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_Slow_lac_rest` | `1` | `1.0 ± 0.3` | `[0.5, 1.8]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_Fast_lac_rest` | `1` | `1.0 ± 0.3` | `[0.5, 1.8]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `[M_lactate]` | `1` | `1.0 ± 0.3` | `[0.5, 1.8]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `[B_lactate]` | `1` | `1.0 ± 0.3` | `[0.5, 1.8]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `[H_lactate]` | `1` | `1.0 ± 0.3` | `[0.5, 1.8]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_Slow_k_basal` | `0.2` | `0.2 ± 0.08` | `[0.05, 0.5]` | mM/min | ✅ |
| `bionumbers_milo_2010` | `M_Fast_k_basal` | `0.2` | `0.2 ± 0.08` | `[0.05, 0.5]` | mM/min | ✅ |
| `bionumbers_milo_2010` | `M_Slow_Km_ADP_gly` | `0.065` | `0.07 ± 0.02` | `[0.04, 0.15]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_Fast_Km_ADP_gly` | `0.065` | `0.07 ± 0.02` | `[0.04, 0.15]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_Slow_k_serca` | `60` | `60.0 ± 15.0` | `[30.0, 120.0]` | min^-1 | ✅ |
| `bionumbers_milo_2010` | `M_Fast_k_serca` | `60` | `60.0 ± 15.0` | `[30.0, 120.0]` | min^-1 | ✅ |
| `bionumbers_milo_2010` | `M_Slow_k_ryr` | `0.25` | `0.25 ± 0.08` | `[0.1, 0.5]` | min^-1 | ✅ |
| `bionumbers_milo_2010` | `M_Fast_k_ryr` | `0.25` | `0.25 ± 0.08` | `[0.1, 0.5]` | min^-1 | ✅ |
| `bionumbers_milo_2010` | `M_Slow_Ki_serca_Pi` | `18` | `18.0 ± 4.0` | `[10.0, 28.0]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_Fast_Ki_serca_Pi` | `18` | `18.0 ± 4.0` | `[10.0, 28.0]` | mmol/L | ✅ |
| `bionumbers_milo_2010` | `M_k_sig_S` | `10` | `10.0 ± 3.0` | `[5.0, 20.0]` | dimensionless | ✅ |
| `bionumbers_milo_2010` | `M_k_sig_F` | `14` | `14.0 ± 4.0` | `[7.0, 25.0]` | dimensionless | ✅ |
| `bionumbers_milo_2010` | `H_tau_HR` | `0.28` | `0.28 ± 0.08` | `[0.15, 0.55]` | min | ✅ |
| `bionumbers_milo_2010` | `VO2_max_cap` | `3.2` | `3.2 ± 0.6` | `[2.0, 5.0]` | relative_flux | ✅ |
| `bionumbers_milo_2010` | `M_legs_MaxPower` | `216` | `112.5 ± 65.0` | `[40.0, 260.0]` | W | ✅ |
| `bionumbers_milo_2010` | `M_lower_back_MaxPower` | `99` | `112.5 ± 65.0` | `[40.0, 260.0]` | W | ✅ |
| `bionumbers_milo_2010` | `M_upper_back_MaxPower` | `81` | `112.5 ± 65.0` | `[40.0, 260.0]` | W | ✅ |
| `bionumbers_milo_2010` | `M_arms_MaxPower` | `54` | `112.5 ± 65.0` | `[40.0, 260.0]` | W | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Slow_v_mito_unit` | `14` | `10.5 ± 1.5` | `[7.5, 14.5]` | mM/min | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Fast_v_mito_unit` | `14` | `10.5 ± 1.5` | `[7.5, 14.5]` | mM/min | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Slow_V_gly_max` | `22` | `22.0 ± 4.0` | `[14.0, 32.0]` | mM/min | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Fast_V_gly_max` | `22` | `22.0 ± 4.0` | `[14.0, 32.0]` | mM/min | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Slow_Ki_lac_gly` | `26` | `26.0 ± 3.0` | `[18.0, 34.0]` | mmol/L | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Fast_Ki_lac_gly` | `26` | `26.0 ± 3.0` | `[18.0, 34.0]` | mmol/L | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Slow_Ki_Pi` | `13.5` | `13.5 ± 2.0` | `[9.0, 18.0]` | mmol/L | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Fast_Ki_Pi` | `13.5` | `13.5 ± 2.0` | `[9.0, 18.0]` | mmol/L | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Slow_Ki_H` | `9` | `9.0 ± 2.0` | `[6.0, 15.0]` | mmol/L | ✅ |
| `bogdanis_1995_sprint_recovery` | `M_Fast_Ki_H` | `9` | `9.0 ± 2.0` | `[6.0, 15.0]` | mmol/L | ✅ |
| `bogdanis_1995_sprint_recovery` | `Dynamic: (PCr_90s - PCr_sprint) / (PCr_0 - PCr_sprint)` | `0.5127` | `0.56 ± 0.05` | `[0.5, 0.85]` | fraction | ✅ |
| `botella_2025_mict_vs_sit_individual` | `Individual(Botella2025_MICT_n10): legs_Vv_mito_8wk_fold` | `1.224` | `1.193` | `[0.709, 1.678]` | fold_change | ✅ |
| `botella_2025_mict_vs_sit_individual` | `Individual(Botella2025_SIT_n12): legs_Vv_mito_8wk_fold` | `1.101` | `1.158` | `[0.361, 1.956]` | fold_change | ✅ |
| `botella_2025_mict_vs_sit_individual` | `GroupMean(Botella2025_MICT): Maintained_Power_scale_8wk_fold` | `1.14` | `1.116` | `[0.942, 1.291]` | fold_change | ✅ |
| `botella_2025_mict_vs_sit_individual` | `GroupMean(Botella2025_SIT): Maintained_Power_scale_8wk_fold` | `1.063` | `1.067` | `[0.939, 1.195]` | fold_change | ✅ |
| `botella_2025_mict_vs_sit_individual` | `Contrast(Botella2025_MICT_minus_SIT): Maintained_Power_scale_8wk_fold_diff` | `0.07685` | `0.05 ± 0.033` | `[-0.015, 0.114]` | fold_change_diff | ✅ |
| `botella_2025_mict_vs_sit_individual` | `GroupMean(Botella2025_MICT): VO2_max_scale_8wk_fold` | `1.104` | `1.033` | `[0.907, 1.16]` | fold_change | ✅ |
| `botella_2025_mict_vs_sit_individual` | `GroupMean(Botella2025_SIT): VO2_max_scale_8wk_fold` | `1.074` | `1.028` | `[0.883, 1.174]` | fold_change | ✅ |
| `brooks_2018_lactate_shuttle` | `M_Slow_k_lac_ox` | `0.37` | `0.25 ± 0.06` | `[0.12, 0.45]` | dimensionless | ✅ |
| `brooks_2018_lactate_shuttle` | `M_Fast_k_lac_ox` | `0.37` | `0.25 ± 0.06` | `[0.12, 0.45]` | dimensionless | ✅ |
| `brooks_2018_lactate_shuttle` | `M_k_mct1_slow` | `2` | `2.0 ± 0.5` | `[1.0, 3.5]` | min^-1 | ✅ |
| `brooks_2018_lactate_shuttle` | `M_k_mct4_fast` | `3.5` | `3.5 ± 0.8` | `[2.0, 5.5]` | min^-1 | ✅ |
| `brooks_2018_lactate_shuttle` | `k_mct4` | `0.4` | `0.25 ± 0.08` | `[0.1, 0.5]` | min^-1 | ✅ |
| `brooks_2018_lactate_shuttle` | `k_mct1` | `0.55` | `0.35 ± 0.1` | `[0.15, 0.65]` | min^-1 | ✅ |
| `brooks_2018_lactate_shuttle` | `H_k_clear` | `0.35` | `0.3 ± 0.08` | `[0.15, 0.6]` | min^-1 | ✅ |
| `broome_2022_middleaged_untrained` | `Prior(VO2max_rel, M, middle_aged, untrained)` | `37.74` | `39.6` | `[24.1, 55.1]` | mL/kg/min | ✅ |
| `buga_2022_welltrained_runners` | `Prior(VO2max_rel, M, endurance_trained)` | `61.26` | `61.9` | `[49.9, 73.9]` | mL/kg/min | ✅ |
| `burr_2019_middleaged_hict` | `Prior(VO2max_rel, all, middle_aged, recreationally_active)` | `39.57` | `43.0` | `[31.2, 54.8]` | mL/kg/min | ✅ |
| `cardinale_2021_elite_intensified` | `Dynamic(adaptation.ant): Cardinale_4wk_legs_AeroCap_fold` | `1.117` | `0.8 ± 0.06` | `[0.68, 0.92]` | fold_change | 🎯 |
| `cardinale_2021_elite_intensified` | `Dynamic(adaptation.ant): Cardinale_4wk_legs_Vv_mito_fold` | `1.087` | `1.11 ± 0.05` | `[1.01, 1.21]` | fold_change | ✅ |
| `cardinale_2021_elite_intensified` | `Dynamic(adaptation.ant): Cardinale_4wk_VO2_max_scale_fold` | `0.9842` | `1.05 ± 0.01` | `[1.02, 1.08]` | fold_change | 🎯 |
| `cardinale_2021_elite_intensified` | `Dynamic(adaptation.ant): Cardinale_4wk_Maintained_Power_scale_fold` | `0.9859` | `1.05 ± 0.01` | `[1.02, 1.08]` | fold_change | 🎯 |
| `casey_1996_creatine_sprint_atp` | `[M_Fast_PCr] + [M_Fast_Cr]` | `35.75` | `37.9 ± 2.5` | `[32.0, 43.0]` | mmol/L | ✅ |
| `casey_1996_creatine_sprint_atp` | `Dynamic: 100 * (dATP_placebo - dATP_Cr) / dATP_placebo` | `36.84` | `30.7 ± 12.2` | `[12.0, 52.0]` | % | ✅ |
| `cerezuela_2018_welltrained_runners` | `Prior(VO2max_rel, M, endurance_trained)` | `62.74` | `60.2` | `[51.8, 68.6]` | mL/kg/min | ✅ |
| `coyle_1988_fiber_type_lactate_step` | `M_legs_alpha_slow` | `0.5` | `0.5 ± 0.06` | `[0.38, 0.68]` | fraction | ✅ |
| `coyle_1988_fiber_type_lactate_step` | `Dynamic: [B_lactate](alpha_slow=0.469) / [B_lactate](alpha_slow=0.667) at submaximal cycling` | `2.432` | `2.0 ± 0.35` | `[1.3, 2.8]` | ratio | ✅ |
| `dai_2025_elite_rowers` | `Prior(VO2max_rel, M, elite)` | `74.32` | `64.5 ± 1.114` | `[46.5, 82.5]` | mL/kg/min | ✅ |
| `decroix_2017_welltrained_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `62.51` | `63.0` | `[56.14, 69.86]` | mL/kg/min | ✅ |
| `delcoso_2009_endurance_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `62.16` | `61.0 ± 3.024` | `[43.0, 79.0]` | mL/kg/min | ✅ |
| `dohlmann_2018_hit_intrinsic_mito` | `Dynamic(adaptation.ant): Dohlmann_6wk_VO2_max_scale_fold` | `1.128` | `1.077` | `[0.906, 1.248]` | fold_change | ✅ |
| `dohlmann_2018_hit_intrinsic_mito` | `Dynamic(adaptation.ant): Dohlmann_6wk_legs_AeroCap_fold` | `1.202` | `1.175` | `[0.907, 1.444]` | fold_change | ✅ |
| `dohlmann_2018_hit_intrinsic_mito` | `Dynamic(adaptation.ant): Dohlmann_6wk_legs_Vv_mito_fold` | `1.22` | `1.143` | `[0.784, 1.502]` | fold_change | ✅ |
| `dohlmann_2018_hit_intrinsic_mito` | `Dynamic(adaptation.ant): Dohlmann_6wk_legs_Q_mito` | `0.9669` | `1.0` | `[0.92, 1.08]` | fold_change | ✅ |
| `edvardsen_2011_fit_women` | `Prior(VO2max_rel, F, young_adult, endurance_trained)` | `50.25` | `55.9 ± 1.395` | `[37.9, 73.9]` | mL/kg/min | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_VO2_max_scale_16wk` | `1.03` | `1.013` | `[0.9699, 1.0561]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_POL_VO2_max_scale_16wk` | `1.039` | `1.021` | `[0.9622, 1.0798]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_POL_VO2_max_scale_16wk` | `1.037` | `1.03` | `[0.9751, 1.0849]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_POL_PYR_VO2_max_scale_16wk` | `1.036` | `1.03` | `[0.9771, 1.0829]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_POL_VO2_max_scale_wk9_16` | `1.001` | `1.0` | `[0.9745, 1.0255]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_POL_VO2_max_scale_wk9_16` | `1.016` | `1.027` | `[0.9956, 1.0584]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_Maintained_Power_scale_16wk` | `1.017` | `1.006` | `[0.9942, 1.0178]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_POL_Maintained_Power_scale_16wk` | `1.001` | `1.012` | `[0.9904, 1.0336]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_POL_Maintained_Power_scale_16wk` | `1.003` | `1.015` | `[1.0013, 1.0287]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_POL_PYR_Maintained_Power_scale_16wk` | `1.018` | `1.009` | `[0.9933, 1.0247]` | fold_change | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_POL_minus_POL_VO2_max_scale_wk9_16` | `0.01423` | `0.027 ± 0.0053` | `[0.0166, 0.0374]` | fold_diff | 🎯 |
| `filipas_2022_pyramidal_vs_polarized` | `Dynamic(adaptation.ant): Filipas_PYR_POL_minus_PYR_Maintained_Power_scale_16wk` | `-0.01426` | `0.009 ± 0.0024` | `[0.0043, 0.0137]` | fold_diff | 🎯 |
| `flockhart_2021_excessive_hiit` | `Dynamic(adaptation.ant): Flockhart_ET_legs_AeroCap_fold` | `0.6929` | `0.6 ± 0.06` | `[0.45, 0.78]` | fold_change | ✅ |
| `flockhart_2021_excessive_hiit` | `Dynamic(adaptation.ant): Flockhart_RE_over_ET_legs_AeroCap_ratio` | `1.541` | `1.67 ± 0.18` | `[1.25, 2.15]` | ratio | ✅ |
| `flockhart_2021_excessive_hiit` | `Dynamic(adaptation.ant): Flockhart_ET_Overtraining_load` | `0.726` | `0.5 ± 0.15` | `[0.2, 2.0]` | au | ✅ |
| `friedmann_2007_endurance_runners` | `Prior(VO2max_rel, M, endurance_trained)` | `62.74` | `67.4 ± 0.896` | `[49.4, 85.4]` | mL/kg/min | ✅ |
| `gertz_1988_myocardial_lactate_exercise` | `Dynamic: [B_lactate] at rest (0 W)` | `0.8142` | `0.64` | `[0.464, 0.816]` | mmol/L | ✅ |
| `gertz_1988_myocardial_lactate_exercise` | `Dynamic: [B_lactate] at 5 min of exercise (102 W, 44% VO2max)` | `1.513` | `1.07` | `[0.0, 2.364]` | mmol/L | ✅ |
| `gertz_1988_myocardial_lactate_exercise` | `Dynamic: J_import(102 W, 5 min) / J_import(rest)` | `2.166` | `3.45 ± 1.23` | `[1.04, 5.86]` | fold | ✅ |
| `granata_2016_sit_vs_hiit_mict` | `Dynamic(adaptation.ant): GranataSIT_4wk_legs_AeroCap_fold` | `0.9402` | `1.25 ± 0.06` | `[1.13, 1.37]` | fold_change | 🎯 |
| `granata_2016_sit_vs_hiit_mict` | `Dynamic(adaptation.ant): GranataSIT_4wk_legs_Vv_mito_fold` | `0.9428` | `1.0 ± 0.06` | `[0.88, 1.12]` | fold_change | ✅ |
| `granata_2016_sit_vs_hiit_mict` | `Dynamic(adaptation.ant): GranataSIT_4wk_legs_Q_mito` | `1.018` | `1.25 ± 0.08` | `[1.1, 1.4]` | fold_change | 🎯 |
| `granata_2016_volume_phases` | `Dynamic(adaptation.ant): Granata_HVT_legs_Vv_mito_fold` | `1.475` | `1.42 ± 0.08` | `[1.3, 1.55]` | fold_change | ✅ |
| `granata_2016_volume_phases` | `Dynamic(adaptation.ant): Granata_RVT_legs_Vv_mito_fold` | `1.221` | `1.25 ± 0.08` | `[1.14, 1.38]` | fold_change | ✅ |
| `gunnarsson_2019_trained_sprints` | `Dynamic(adaptation.ant): Gunnarsson_C_legs_Vv_mito_8wk` | `1.057` | `0.946` | `[0.0, 2.006]` | fold_change | ✅ |
| `gunnarsson_2019_trained_sprints` | `Dynamic(adaptation.ant): Gunnarsson_CS_legs_Vv_mito_8wk` | `1.108` | `1.024` | `[0.477, 1.571]` | fold_change | ✅ |
| `gunnarsson_2019_trained_sprints` | `Dynamic(adaptation.ant): Gunnarsson_CS_Fast_V_mito_8wk` | `1.103` | `1.13` | `[1.09, 1.17]` | fold_change | ✅ |
| `halestrap_2000_mct4_efflux` | `M_Km_MCT1` | `4.4` | `4.4 ± 0.6` | `[3.0, 6.0]` | mmol/L | ✅ |
| `halestrap_2000_mct4_efflux` | `M_legs_Km_MCT1` | `4.4` | `4.4 ± 0.6` | `[3.0, 6.0]` | mmol/L | ✅ |
| `halestrap_2000_mct4_efflux` | `M_Km_MCT4` | `28` | `28.0 ± 3.5` | `[20.0, 36.0]` | mmol/L | ✅ |
| `halestrap_2000_mct4_efflux` | `M_legs_Km_MCT4` | `28` | `28.0 ± 3.5` | `[20.0, 36.0]` | mmol/L | ✅ |
| `halestrap_2000_mct4_efflux` | `M_legs_Km_MCT4 / M_legs_Km_MCT1` | `6.364` | `6.36 ± 1.0` | `[4.5, 9.5]` | dimensionless | ✅ |
| `haseler_1999_fio2_pcr_recovery` | `O2_sat_normox` | `0.8` | `0.8 ± 0.06` | `[0.7, 0.9]` | fraction | ✅ |
| `haseler_1999_fio2_pcr_recovery` | `Dynamic: passive PCr recovery tau (FiO2 = 1.00, trained muscle)` | `24.6` | `20.0 ± 1.8` | `[15.5, 25.5]` | s | ✅ |
| `haseler_1999_fio2_pcr_recovery` | `Dynamic: passive PCr recovery tau (FiO2 = 0.21, trained muscle)` | `30.16` | `25.0 ± 2.7` | `[19.0, 31.5]` | s | ✅ |
| `haseler_1999_fio2_pcr_recovery` | `Dynamic: passive PCr recovery tau (FiO2 = 0.10, trained muscle)` | `41` | `33.5 ± 4.1` | `[25.0, 42.5]` | s | ✅ |
| `hausswirth_2014_overreaching_sleep` | `Dynamic(adaptation.ant): Hausswirth_FOR_Sleep_eff_rel_change` | `-0.02142` | `-0.016 ± 0.0023` | `[-0.028, -0.004]` | rel_change | ✅ |
| `hausswirth_2014_overreaching_sleep` | `Dynamic(adaptation.ant): Hausswirth_FOR_Sleep_duration_rel_change` | `-0.04218` | `-0.079 ± 0.0223` | `[-0.14, -0.02]` | rel_change | ✅ |
| `heinonen_2026_recreational_cardiac_gu` | `Prior(VO2max_rel, M, recreationally_active)` | `51.67` | `54.0 ± 2.449` | `[36.0, 72.0]` | mL/kg/min | ✅ |
| `henriksson_1977_mito_timecourse` | `Dynamic(adaptation.ant): legs_Vv_mito_8wk` | `1.401` | `1.335 ± 0.06` | `[1.24, 1.44]` | fold_change | ✅ |
| `henriksson_1977_mito_timecourse` | `Dynamic(adaptation.ant): VO2_max_scale_8wk` | `1.141` | `1.19 ± 0.04` | `[1.12, 1.26]` | fold_change | ✅ |
| `henriksson_1977_mito_timecourse` | `Dynamic(adaptation.ant): legs_Vv_mito_6wk_detrain` | `1.026` | `1.0 ± 0.05` | `[0.95, 1.08]` | fold_change | ✅ |
| `henriksson_1977_mito_timecourse` | `Dynamic(adaptation.ant): VO2_max_scale_6wk_detrain` | `1.123` | `1.16 ± 0.04` | `[1.1, 1.22]` | fold_change | ✅ |
| `herbert_2021_older_sedentary_vs_lex` | `Prior(VO2max_rel, M, older_adult, sedentary)` | `25.58` | `27.0 ± 1.455` | `[12.0, 45.0]` | mL/kg/min | ✅ |
| `hickson_1980_concurrent_interference` | `Dynamic(adaptation.ant): Hickson_E_VO2max_fold` | `1.238` | `1.225 ± 0.03` | `[1.14, 1.32]` | fold_change | ✅ |
| `hickson_1980_concurrent_interference` | `Dynamic(adaptation.ant): Hickson_SE_VO2max_fold` | `1.237` | `1.225 ± 0.03` | `[1.13, 1.32]` | fold_change | ✅ |
| `hickson_1980_concurrent_interference` | `Dynamic(adaptation.ant): Hickson_S_VO2max_fold` | `0.9998` | `1.0 ± 0.015` | `[0.96, 1.04]` | fold_change | ✅ |
| `hoppeler_1985_mito_morphometry` | `athlete_mito_scale` | `1` | `1.0 ± 0.4` | `[0.5, 2.2]` | fold_change | ✅ |
| `hoppeler_1985_mito_morphometry` | `Dynamic(adaptation.ant): legs_Vv_mito_6wk` | `1.427` | `1.404 ± 0.08` | `[1.3, 1.52]` | fold_change | ✅ |
| `hoppeler_1985_mito_morphometry` | `Dynamic(adaptation.ant): M_legs_Cap_ratio_6wk` | `1.203` | `1.262 ± 0.06` | `[1.18, 1.36]` | fold_change | ✅ |
| `hoppeler_1985_mito_morphometry` | `Dynamic(adaptation.ant): VO2_max_scale_6wk` | `1.135` | `1.141 ± 0.04` | `[1.08, 1.22]` | fold_change | ✅ |
| `hoppeler_1985_mito_morphometry` | `Dynamic(adaptation.ant): Maintained_Power_scale_6wk` | `1.292` | `1.33 ± 0.06` | `[1.24, 1.42]` | fold_change | ✅ |
| `howald_1985_fiber_ultrastructure` | `Dynamic(adaptation.ant): M_legs_Slow_V_mito_6wk` | `1.382` | `1.35 ± 0.06` | `[1.25, 1.45]` | fold_change | ✅ |
| `howald_1985_fiber_ultrastructure` | `Dynamic(adaptation.ant): M_legs_Fast_V_mito_6wk` | `1.559` | `1.48 ± 0.08` | `[1.35, 1.6]` | fold_change | ✅ |
| `howe_2016_endurance_women` | `Prior(VO2max_rel, F, young_adult, endurance_trained)` | `50.25` | `55.2` | `[46.77, 63.63]` | mL/kg/min | ✅ |
| `iversen_2025_taekwondo_national` | `Prior(VO2max_rel, F, young_adult, endurance_trained)` | `50.25` | `50.5` | `[42.46, 58.54]` | mL/kg/min | ✅ |
| `iversen_2025_taekwondo_national` | `Prior(VO2max_rel, M, young_adult, endurance_trained)` | `61.89` | `58.8` | `[44.49, 73.11]` | mL/kg/min | ✅ |
| `jacobs_2013_mito_quality_tiers` | `CohortBaseline(training.py): elite_over_recreationally_active_VO2_max_scale` | `1.37` | `1.51 ± 0.06` | `[1.35, 1.67]` | ratio | ✅ |
| `jacobs_2013_mito_quality_tiers` | `CohortBaseline(training.py): elite_over_recreationally_active_V_mito` | `1.435` | `1.81 ± 0.25` | `[1.35, 2.3]` | ratio | ✅ |
| `jacobs_2013_mito_quality_tiers` | `CohortBaseline(training.py): elite_over_recreationally_active_Q_mito` | `1.216` | `1.25 ± 0.08` | `[1.08, 1.45]` | ratio | ✅ |
| `jeneson_1996_adp_cooperativity` | `M_Slow_n_H_ADP` | `2` | `2.0 ± 0.15` | `[1.8, 2.5]` | dimensionless | ✅ |
| `jeneson_1996_adp_cooperativity` | `M_Fast_n_H_ADP` | `2` | `2.0 ± 0.15` | `[1.8, 2.5]` | dimensionless | ✅ |
| `jeneson_1996_adp_cooperativity` | `M_Slow_Km_ADP` | `0.03` | `0.03 ± 0.005` | `[0.02, 0.045]` | mmol/L | ✅ |
| `jeneson_1996_adp_cooperativity` | `M_Fast_Km_ADP` | `0.03` | `0.03 ± 0.005` | `[0.02, 0.045]` | mmol/L | ✅ |
| `jeneson_1996_adp_cooperativity` | `Dynamic: Hill plot slope of J_mito vs [ADP] (24-80 uM)` | `2.325` | `2.15 ± 0.2` | `[1.85, 2.6]` | dimensionless | ✅ |
| `jeppesen_2006_mito_myopathy_training` | `Dynamic(adaptation.ant): Jeppesen_Healthy_12wk_VO2_max_scale_fold` | `1.159` | `1.17 ± 0.03` | `[1.1, 1.24]` | fold_change | ✅ |
| `jeppesen_2006_mito_myopathy_training` | `Dynamic(adaptation.ant): Jeppesen_Healthy_12wk_legs_Vv_mito_fold` | `1.471` | `1.65 ± 0.12` | `[1.4, 1.9]` | fold_change | ✅ |
| `jeppesen_2006_mito_myopathy_training` | `Dynamic(adaptation.ant): Jeppesen_Decond_8wk_legs_Vv_mito_fold` | `1.097` | `1.0 ± 0.08` | `[0.92, 1.15]` | fold_change | ✅ |
| `jin_2025_welltrained_runners` | `Prior(VO2max_rel, M, endurance_trained)` | `63.32` | `67.4 ± 1.006` | `[49.4, 85.4]` | mL/kg/min | ✅ |
| `jones_2008_31p_mrs_critical_power` | `Dynamic: M_legs_PCr_total (% baseline) at 20 min @ 0.90 * P_CP` | `76.82` | `68.0 ± 11.0` | `[55.0, 90.0]` | % baseline | ✅ |
| `jones_2008_31p_mrs_critical_power` | `Dynamic: M_legs_Pi_total (% baseline) at 20 min @ 0.90 * P_CP` | `402.1` | `314.0 ± 108.0` | `[150.0, 530.0]` | % baseline | ✅ |
| `jones_2008_31p_mrs_critical_power` | `Dynamic: M_legs_PCr_total (% baseline) at 15 min @ 1.10 * P_CP` | `39.36` | `26.0 ± 16.0` | `[10.0, 52.0]` | % baseline | ✅ |
| `jones_2020_recreational_hiit` | `Prior(VO2max_rel, all, recreationally_active)` | `46.14` | `38.82 ± 2.529` | `[20.8, 56.8]` | mL/kg/min | ✅ |
| `jozkow_2019_middleaged_marathoners` | `Prior(VO2max_rel, M, middle_aged, endurance_trained)` | `53.69` | `51.1` | `[47.77, 54.43]` | mL/kg/min | ✅ |
| `jozkow_2019_middleaged_marathoners` | `Prior(HR_max, M, middle_aged, endurance_trained)` | `172.3` | `170.0` | `[166.08, 173.92]` | bpm | ✅ |
| `kemp_2007_31p_mrs` | `[M_Slow_ATP]` | `8` | `8.2 ± 0.4` | `[7.4, 9.0]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Fast_ATP]` | `8` | `8.2 ± 0.4` | `[7.4, 9.0]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Slow_PCr]` | `26` | `26.0 ± 2.0` | `[22.0, 35.0]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Fast_PCr]` | `26` | `26.0 ± 2.0` | `[22.0, 35.0]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Slow_Cr]` | `9.75` | `12.0 ± 2.0` | `[8.0, 18.0]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Fast_Cr]` | `9.75` | `12.0 ± 2.0` | `[8.0, 18.0]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Slow_Pi]` | `2` | `2.0 ± 0.5` | `[1.5, 4.8]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Fast_Pi]` | `2` | `2.0 ± 0.5` | `[1.5, 4.8]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Slow_Pi_rest` | `2` | `2.0 ± 0.5` | `[1.5, 4.8]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Fast_Pi_rest` | `2` | `2.0 ± 0.5` | `[1.5, 4.8]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Slow_ADP]` | `0.015` | `0.015 ± 0.005` | `[0.005, 0.035]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `[M_Fast_ADP]` | `0.015` | `0.015 ± 0.005` | `[0.005, 0.035]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Slow_Km_ADP` | `0.03` | `0.025 ± 0.008` | `[0.015, 0.05]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Fast_Km_ADP` | `0.03` | `0.025 ± 0.008` | `[0.015, 0.05]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Slow_Km_Pi` | `2` | `2.5 ± 0.5` | `[1.0, 4.5]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Fast_Km_Pi` | `2` | `2.5 ± 0.5` | `[1.0, 4.5]` | mmol/L | ✅ |
| `kemp_2007_31p_mrs` | `M_Slow_k_ck_f / M_Slow_k_ck_r` | `200` | `133.3 ± 25.0` | `[80.0, 220.0]` | dimensionless | ✅ |
| `kemp_2007_31p_mrs` | `M_Fast_k_ck_f / M_Fast_k_ck_r` | `200` | `133.3 ± 25.0` | `[80.0, 220.0]` | dimensionless | ✅ |
| `killer_2017_intensified_sleep` | `Dynamic(adaptation.ant): Killer_IT9d_Sleep_eff_delta_pp` | `-1.678` | `-5.3 ± 1.9` | `[-9.5, -1.5]` | percentage_points | ✅ |
| `killer_2017_intensified_sleep` | `Dynamic(adaptation.ant): Killer_IT9d_PctSleepTime_delta_pp` | `-3.269` | `-5.4 ± 0.75` | `[-8.0, -2.5]` | percentage_points | ✅ |
| `liao_2019_welltrained_triathletes` | `Prior(VO2max_rel, M, endurance_trained)` | `63.32` | `59.4 ± 0.443` | `[41.4, 77.4]` | mL/kg/min | ✅ |
| `luthi_1986_resistance_hypertrophy` | `Dynamic(adaptation.ant): M_legs_A_CSA_total_6wk_resist` | `1.108` | `1.092 ± 0.03` | `[1.05, 1.15]` | fold_change | ✅ |
| `luthi_1986_resistance_hypertrophy` | `Dynamic(adaptation.ant): M_legs_V_mito_total_6wk_resist` | `1` | `1.0 ± 0.03` | `[0.95, 1.05]` | fold_change | ✅ |
| `luthi_1986_resistance_hypertrophy` | `Dynamic(adaptation.ant): legs_Vv_mito_6wk_resist` | `0.9022` | `0.904 ± 0.03` | `[0.86, 0.95]` | fold_change | ✅ |
| `macinnis_2019_trained_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `62.74` | `71.0 ± 1.768` | `[53.0, 89.0]` | mL/kg/min | ✅ |
| `mannion_1997_erector_spinae` | `M_lower_back_alpha_slow` | `0.72` | `0.7 ± 0.05` | `[0.64, 0.78]` | fraction | ✅ |
| `mcmahon_2019_elite_female_hockey` | `Prior(VO2max_rel, F, young_adult, elite)` | `59.26` | `57.5 ± 1.376` | `[39.5, 75.5]` | mL/kg/min | ✅ |
| `moesgaard_2026_individual_hypertrophy` | `Individual(Moesgaard2026_n23): M_legs_Slow_A_CSA_8wk_fold` | `1.158` | `1.1703` | `[0.7145, 1.6261]` | fold_change | ✅ |
| `moesgaard_2026_individual_hypertrophy` | `Individual(Moesgaard2026_n23): M_legs_Fast_A_CSA_8wk_fold` | `1.215` | `1.3101` | `[0.7587, 1.8615]` | fold_change | ✅ |
| `morrison_2025_sex_vo2max` | `Prior(VO2max_rel, M, endurance_trained)` | `59.74` | `53.8` | `[41.26, 66.34]` | mL/kg/min | ✅ |
| `oncel_2026_elite_runners` | `Prior(VO2max_rel, M, elite)` | `73.64` | `71.8` | `[62.2, 81.4]` | mL/kg/min | ✅ |
| `parcell_2004_endurance_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `62.16` | `59.5 ± 1.194` | `[41.5, 77.5]` | mL/kg/min | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Individual(Pataky2025_HIIT_clean_n5): legs_Vv_mito_12wk_fold` | `1.36` | `1.5511` | `[0.9309, 2.1713]` | fold_change | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Individual(Pataky2025_HIIT_clean_n6): VO2_max_scale_12wk_fold` | `1.166` | `1.214` | `[0.9545, 1.4734]` | fold_change | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Individual(Pataky2025_RT_clean_n5): legs_Strength_1RM_12wk_fold` | `1.405` | `1.3724` | `[1.0962, 1.6486]` | fold_change | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Individual(Pataky2025_RT_clean_n5): WholeBody_FFM_scale_12wk_fold` | `1.038` | `1.0371` | `[0.9928, 1.0813]` | fold_change | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Contrast(Pataky2025_HIIT_minus_RT_clean): VO2_max_scale_12wk_fold_diff` | `0.1659` | `0.2128 ± 0.0601` | `[0.095, 0.3307]` | fold_change_diff | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Contrast(Pataky2025_HIIT_minus_RT_clean): legs_Vv_mito_12wk_fold_diff` | `0.5052` | `0.573 ± 0.177` | `[0.2261, 0.9199]` | fold_change_diff | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Contrast(Pataky2025_HIIT_minus_RT_clean): legs_Strength_1RM_12wk_fold_diff` | `-0.3317` | `-0.2847 ± 0.0732` | `[-0.4282, -0.1411]` | fold_change_diff | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `Contrast(Pataky2025_HIIT_minus_RT_clean): WholeBody_FFM_scale_12wk_fold_diff` | `-0.03759` | `-0.0319 ± 0.014` | `[-0.0594, -0.0045]` | fold_change_diff | ✅ |
| `paulsen_2014_antioxidants_mito` | `Dynamic(adaptation.ant): Paulsen_Placebo_VO2max_fold` | `1.132` | `1.08` | `[0.982, 1.178]` | fold_change | ✅ |
| `paulsen_2014_antioxidants_mito` | `Dynamic(adaptation.ant): Paulsen_VitCE_VO2max_fold` | `1.132` | `1.08` | `[0.982, 1.178]` | fold_change | ✅ |
| `paulsen_2014_antioxidants_mito` | `Dynamic(adaptation.ant): Paulsen_VitCE_minus_Placebo_VO2max_fold` | `-0.0004553` | `0.0 ± 0.014` | `[-0.027, 0.027]` | fold_diff | ✅ |
| `paulsen_2014_antioxidants_mito` | `Dynamic(adaptation.ant): Paulsen_Placebo_legs_Vv_mito_fold` | `1.251` | `1.59` | `[1.0, 3.49]` | fold_change | ✅ |
| `paulsen_2014_antioxidants_mito` | `Dynamic(adaptation.ant): Paulsen_VitCE_legs_Vv_mito_fold` | `1.096` | `0.87` | `[0.0, 1.93]` | fold_change | ✅ |
| `pontzer_2019_sustained_metabolic_scope` | `Dynamic(adaptation.ant): Additive_Scope_rest` | `1.6` | `1.76` | `[1.59, 1.92]` | x_BMR | ✅ |
| `pontzer_2019_sustained_metabolic_scope` | `Dynamic(adaptation.ant): SusMS_ceiling_untrained` | `2.5` | `2.36` | `[1.2, 3.52]` | x_BMR | ✅ |
| `pontzer_2019_sustained_metabolic_scope` | `Dynamic(adaptation.ant): Metabolic_Compensation_high_load` | `0.2681` | `0.34` | `[0.23, 0.53]` | x_BMR | ✅ |
| `romarate_2025_endurance_cyclists` | `Prior(VO2max_rel, all, endurance_trained)` | `56.44` | `60.3` | `[46.58, 74.02]` | mL/kg/min | ✅ |
| `ronnestad_2025_mit_vs_hit_block` | `Dynamic(adaptation.ant): Ronnestad2025_MIT_VO2_max_scale` | `0.9907` | `1.016` | `[0.94, 1.092]` | fold_change | ✅ |
| `ronnestad_2025_mit_vs_hit_block` | `Dynamic(adaptation.ant): Ronnestad2025_MIT_Maintained_Power_scale` | `1.009` | `1.045` | `[0.957, 1.133]` | fold_change | ✅ |
| `ronnestad_2025_mit_vs_hit_block` | `Dynamic(adaptation.ant): Ronnestad2025_HIT_VO2_max_scale` | `0.988` | `1.024` | `[0.947, 1.101]` | fold_change | ✅ |
| `ronnestad_2025_mit_vs_hit_block` | `Dynamic(adaptation.ant): Ronnestad2025_HIT_Maintained_Power_scale` | `0.9605` | `1.021` | `[0.968, 1.074]` | fold_change | 🎯 |
| `sagat_2023_older_adults` | `Prior(VO2max_rel, M, older_adult, untrained)` | `31.04` | `30.5` | `[12.86, 48.14]` | mL/kg/min | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs_PCr_total after 10 min @ 40% VO2max` | `23.43` | `23.57` | `[19.43, 27.7]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs_PCr_total after 10 min @ 75% VO2max` | `19.27` | `11.23` | `[5.24, 17.22]` | mmol/L | 🎯 |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs_PCr_total at fatigue (4.8 min) @ 100% VO2max` | `9.706` | `5.53` | `[0.0, 15.66]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs ATP (fiber-weighted) at fatigue (4.8 min) @ 100% VO2max` | `6.494` | `6.63` | `[5.39, 7.87]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs delta Pi (fiber-weighted) after 10 min @ 40% VO2max` | `2.575` | `3.1` | `[0.83, 5.37]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs delta Pi (fiber-weighted) after 10 min @ 75% VO2max` | `6.748` | `14.1` | `[6.04, 22.16]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs delta Pi (fiber-weighted) at fatigue (4.8 min) @ 100% VO2max` | `17.8` | `19.9` | `[11.64, 28.16]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs_Lac_intra after 10 min @ 40% VO2max` | `2.402` | `0.9` | `[0.0, 2.14]` | mmol/L | 🎯 |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs_Lac_intra after 10 min @ 75% VO2max` | `9.553` | `11.17` | `[0.63, 21.7]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: M_legs_Lac_intra at fatigue (4.8 min) @ 100% VO2max` | `24.2` | `33.33` | `[21.97, 44.7]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: B_lactate after 9-10 min @ 40% VO2max` | `1.743` | `1.4` | `[0.78, 2.02]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: B_lactate after 9 min @ 75% VO2max` | `4.872` | `4.3` | `[0.58, 8.02]` | mmol/L | ✅ |
| `sahlin_1987_step_phosphates_lactate` | `Dynamic: B_lactate 5 min post-fatigue after 100% VO2max` | `12.62` | `11.3` | `[8.82, 13.78]` | mmol/L | ✅ |
| `saner_2021_sleep_restriction_mito` | `Dynamic(adaptation.ant): Saner2021_NS_legs_Q_mito_fold` | `1` | `0.9` | `[0.731, 1.069]` | fold_change | ✅ |
| `saner_2021_sleep_restriction_mito` | `Dynamic(adaptation.ant): Saner2021_SR_legs_Q_mito_fold` | `1` | `0.82` | `[0.546, 1.094]` | fold_change | ✅ |
| `saner_2021_sleep_restriction_mito` | `Dynamic(adaptation.ant): Saner2021_SR_EX_legs_Q_mito_fold` | `0.9896` | `0.991` | `[0.707, 1.275]` | fold_change | ✅ |
| `saner_2021_sleep_restriction_mito` | `Dynamic(adaptation.ant): Saner2021_SR_minus_NS_legs_Q_mito_fold` | `0` | `-0.08 ± 0.058` | `[-0.194, 0.034]` | fold_diff | ✅ |
| `saner_2021_sleep_restriction_mito` | `Dynamic(adaptation.ant): Saner2021_SR_EX_minus_SR_legs_Q_mito_fold` | `-0.01039` | `0.171 ± 0.071` | `[0.031, 0.311]` | fold_diff | 🎯 |
| `schiaffino_2011_fiber_types` | `M_Slow_N_mito` | `2.15` | `2.15 ± 0.35` | `[1.5, 3.0]` | relative_units | ✅ |
| `schiaffino_2011_fiber_types` | `M_base_Slow_N_mito` | `2.15` | `2.15 ± 0.35` | `[1.5, 3.0]` | relative_units | ✅ |
| `schiaffino_2011_fiber_types` | `M_Fast_N_mito` | `0.72` | `0.72 ± 0.15` | `[0.35, 1.1]` | relative_units | ✅ |
| `schiaffino_2011_fiber_types` | `M_base_Fast_N_mito` | `0.72` | `0.72 ± 0.15` | `[0.35, 1.1]` | relative_units | ✅ |
| `schiaffino_2011_fiber_types` | `M_Slow_K_Ca` | `0.002` | `0.002 ± 0.0005` | `[0.001, 0.004]` | mmol/L | ✅ |
| `schiaffino_2011_fiber_types` | `M_Fast_K_Ca` | `0.002` | `0.002 ± 0.0005` | `[0.001, 0.004]` | mmol/L | ✅ |
| `schiaffino_2011_fiber_types` | `M_legs_alpha_slow` | `0.5` | `0.5 ± 0.06` | `[0.42, 0.58]` | fraction | ✅ |
| `schiaffino_2011_fiber_types` | `M_alpha_slow` | `0.55` | `0.5 ± 0.06` | `[0.42, 0.58]` | fraction | ✅ |
| `schiaffino_2011_fiber_types` | `M_upper_back_alpha_slow` | `0.55` | `0.55 ± 0.06` | `[0.45, 0.65]` | fraction | ✅ |
| `schiaffino_2011_fiber_types` | `M_arms_alpha_slow` | `0.42` | `0.42 ± 0.05` | `[0.35, 0.48]` | fraction | ✅ |
| `schiaffino_2011_fiber_types` | `M_Slow_N_mito / M_Fast_N_mito` | `2.986` | `3.0 ± 0.5` | `[2.3, 4.2]` | dimensionless | ✅ |
| `schipper_2025_recreational_endurance` | `Prior(VO2max_rel, all, recreationally_active)` | `45.97` | `53.1 ± 0.742` | `[35.1, 71.1]` | mL/kg/min | ✅ |
| `schwerzmann_1989_mito_oxidative_capacity` | `M_Slow_v_mito_unit` | `14` | `10.5 ± 1.5` | `[7.5, 14.5]` | mM/min | ✅ |
| `schwerzmann_1989_mito_oxidative_capacity` | `M_Fast_v_mito_unit` | `14` | `10.5 ± 1.5` | `[7.5, 14.5]` | mM/min | ✅ |
| `schytz_2024_cristae_invariance` | `Cohort(recreationally_active): V_mito` | `1.15` | `1.18 ± 0.08` | `[1.08, 1.3]` | fold_change | ✅ |
| `schytz_2024_cristae_invariance` | `Cohort(trained): V_mito` | `1.45` | `1.45 ± 0.12` | `[1.3, 1.65]` | fold_change | ✅ |
| `schytz_2024_cristae_invariance` | `Cohort(elite): V_mito` | `1.65` | `1.68 ± 0.15` | `[1.5, 1.9]` | fold_change | ✅ |
| `scribbans_2014_recreational_lvhit` | `Prior(VO2max_rel, all, recreationally_active)` | `46.57` | `48.0` | `[34.2, 61.7]` | mL/kg/min | ✅ |
| `scribbans_2014_recreational_lvhit` | `Dynamic(adaptation.ant): VO2_max_scale_END_6wk` | `1.078` | `1.147` | `[0.642, 1.653]` | fold_change | ✅ |
| `scribbans_2014_recreational_lvhit` | `Dynamic(adaptation.ant): VO2_max_scale_LVHIT_6wk` | `1.046` | `1.137` | `[0.759, 1.514]` | fold_change | ✅ |
| `scribbans_2014_recreational_lvhit` | `Dynamic(adaptation.ant): VO2_max_scale_LVHIT_minus_END_6wk` | `-0.03255` | `-0.011 ± 0.105` | `[-0.217, 0.196]` | fold_diff | ✅ |
| `seaborne_2018_individual_retraining` | `Individual(Seaborne2018_n8): M_legs_A_CSA_7wk_train_fold` | `1.092` | `1.07 ± 0.01` | `[1.051, 1.089]` | fold_change | 🎯 |
| `seaborne_2018_individual_retraining` | `Individual(Seaborne2018_n8): M_legs_A_CSA_7wk_detrain_fold` | `1.076` | `1.021 ± 0.007` | `[1.007, 1.034]` | fold_change | 🎯 |
| `seaborne_2018_individual_retraining` | `Individual(Seaborne2018_n7): M_legs_A_CSA_7wk_retrain_fold` | `1.162` | `1.124 ± 0.013` | `[1.099, 1.149]` | fold_change | 🎯 |
| `sjogaard_1982_muscle_fluid_spaces` | `M_f_interstitial` | `0.16` | `0.16 ± 0.025` | `[0.11, 0.22]` | L H2Oe / L H2Oi | ✅ |
| `sjogaard_1982_muscle_fluid_spaces` | `M_legs_f_interstitial` | `0.16` | `0.16 ± 0.025` | `[0.11, 0.22]` | L H2Oe / L H2Oi | ✅ |
| `sjogaard_1982_muscle_fluid_spaces` | `Dynamic: M_legs_Lac_intra after 3x3 min @ 120% P_VO2max` | `28.58` | `30.6 ± 3.5` | `[21.0, 39.0]` | mmol/L | ✅ |
| `sjogaard_1982_muscle_fluid_spaces` | `Dynamic: [M_legs_lactate] after 3x3 min @ 120% P_VO2max` | `16.77` | `13.6 ± 2.2` | `[9.0, 20.0]` | mmol/L | ✅ |
| `sjogaard_1982_muscle_fluid_spaces` | `Dynamic: M_legs_Lac_intra / [M_legs_lactate]` | `1.704` | `2.25 ± 0.3` | `[1.55, 2.9]` | dimensionless | ✅ |
| `skein_2011_sleep_deprivation_glycogen` | `Dynamic(adaptation.ant): Skein2011_SDEP2_over_CONT2_Glycogen_ratio` | `1` | `0.763 ± 0.085` | `[0.62, 0.91]` | ratio | 🎯 |
| `spahiu_2026_recreational_supine_vo2peak` | `Prior(VO2max_rel, all, recreationally_active)` | `45.97` | `41.87` | `[32.54, 51.2]` | mL/kg/min | ✅ |
| `steele_2021_sedentary_vs_trained` | `Prior(VO2max_rel, M, sedentary)` | `37.28` | `39.9 ± 1.455` | `[21.9, 57.9]` | mL/kg/min | ✅ |
| `stienen_1996_fiber_atpase` | `M_Slow_k_ATPase` | `9.5` | `9.5 ± 2.0` | `[6.0, 15.0]` | mM/min | ✅ |
| `stienen_1996_fiber_atpase` | `M_Fast_k_ATPase` | `48` | `45.0 ± 7.0` | `[30.0, 60.0]` | mM/min | ✅ |
| `stienen_1996_fiber_atpase` | `M_Fast_k_ATPase / M_Slow_k_ATPase` | `5.053` | `4.1 ± 0.7` | `[3.0, 5.5]` | dimensionless | ✅ |
| `stockhausen_1997_step_duration_lactate` | `f_blood_to_musc` | `0.28` | `0.28 ± 0.05` | `[0.18, 0.42]` | L blood / L muscle water | ✅ |
| `stockhausen_1997_step_duration_lactate` | `Dynamic: P_4mM(3-min steps) - P_4mM(8-min steps)` | `26.71` | `24.0 ± 7.0` | `[10.0, 42.0]` | W | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): POL_VO2_max_scale_9wk` | `1.073` | `1.117` | `[0.952, 1.282]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): POL_Maintained_Power_scale_9wk` | `1.039` | `1.081` | `[0.991, 1.171]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): HIIT_VO2_max_scale_9wk` | `1.039` | `1.048` | `[0.938, 1.158]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): HIIT_Maintained_Power_scale_9wk` | `1.001` | `1.056` | `[0.962, 1.15]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): THR_VO2_max_scale_9wk` | `0.9869` | `0.959` | `[0.828, 1.09]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): THR_Maintained_Power_scale_9wk` | `1.019` | `1.014` | `[0.93, 1.098]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): HVT_VO2_max_scale_9wk` | `0.9868` | `1.026` | `[0.938, 1.114]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): HVT_Maintained_Power_scale_9wk` | `1.034` | `1.012` | `[0.883, 1.141]` | fold_change | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): POL_minus_THR_VO2_max_scale_9wk` | `0.08579` | `0.158 ± 0.034` | `[0.092, 0.224]` | fold_diff | 🎯 |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): POL_minus_HVT_VO2_max_scale_9wk` | `0.08585` | `0.091 ± 0.028` | `[0.037, 0.145]` | fold_diff | ✅ |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): POL_minus_THR_Maintained_Power_scale_9wk` | `0.01947` | `0.067 ± 0.02` | `[0.027, 0.107]` | fold_diff | 🎯 |
| `stoggl_2014_polarized_vs_threshold` | `Dynamic(adaptation.ant): POL_minus_HVT_Maintained_Power_scale_9wk` | `0.004843` | `0.069 ± 0.024` | `[0.022, 0.116]` | fold_diff | 🎯 |
| `sunderland_2011_trained_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `58.66` | `61.1 ± 1.697` | `[43.1, 79.1]` | mL/kg/min | ✅ |
| `sylta_2016_hit_periodization` | `Dynamic(adaptation.ant): Sylta_INC_VO2_max_scale_12wk` | `1.067` | `1.058 ± 0.011` | `[1.037, 1.08]` | fold_change | ✅ |
| `sylta_2016_hit_periodization` | `Dynamic(adaptation.ant): Sylta_DEC_VO2_max_scale_12wk` | `1.05` | `1.045 ± 0.011` | `[1.023, 1.068]` | fold_change | ✅ |
| `sylta_2016_hit_periodization` | `Dynamic(adaptation.ant): Sylta_MIX_VO2_max_scale_12wk` | `1.059` | `1.038 ± 0.011` | `[1.015, 1.06]` | fold_change | ✅ |
| `sylta_2016_hit_periodization` | `Dynamic(adaptation.ant): Sylta_INC_Maintained_Power_scale_12wk` | `1.052` | `1.058 ± 0.015` | `[1.027, 1.089]` | fold_change | ✅ |
| `sylta_2016_hit_periodization` | `Dynamic(adaptation.ant): Sylta_DEC_Maintained_Power_scale_12wk` | `1.069` | `1.059 ± 0.016` | `[1.026, 1.092]` | fold_change | ✅ |
| `sylta_2016_hit_periodization` | `Dynamic(adaptation.ant): Sylta_MIX_Maintained_Power_scale_12wk` | `1.059` | `1.029 ± 0.016` | `[0.996, 1.063]` | fold_change | ✅ |
| `thum_2017_recreational_hiit` | `Prior(VO2max_rel, all, recreationally_active)` | `45.06` | `41.4 ± 1.184` | `[23.4, 59.4]` | mL/kg/min | ✅ |
| `timmons_1998_dca_pdh_activation` | `M_Slow_PDHa_basal` | `0.25` | `0.25 ± 0.05` | `[0.15, 0.38]` | fraction | ✅ |
| `timmons_1998_dca_pdh_activation` | `M_Fast_PDHa_basal` | `0.25` | `0.25 ± 0.05` | `[0.15, 0.38]` | fraction | ✅ |
| `timmons_1998_dca_pdh_activation` | `Dynamic: PDHa_rest(DCA) / PDHa_rest(Control)` | `3.2` | `3.0 ± 0.4` | `[2.4, 3.9]` | fold | ✅ |
| `timmons_1998_dca_pdh_activation` | `Dynamic: dPCr_8min(DCA) / dPCr_8min(Control)` | `0.9974` | `1.0 ± 0.08` | `[0.85, 1.15]` | ratio | ✅ |
| `vancutsem_2019_endurance_athletes` | `Prior(VO2max_rel, all, endurance_trained)` | `56.44` | `61.0 ± 1.732` | `[43.0, 79.0]` | mL/kg/min | ✅ |
| `vasquez_2021_welltrained_cyclists` | `Prior(VO2max_rel, M, endurance_trained)` | `62.16` | `70.3 ± 1.703` | `[52.3, 88.3]` | mL/kg/min | ✅ |
| `venckunas_2019_untrained_vs_cyclists` | `Prior(VO2max_rel, M, untrained)` | `45.89` | `42.4 ± 1.739` | `[24.4, 60.4]` | mL/kg/min | ✅ |
| `wilmore_2001_heritage_hr_bp` | `H_HR_rest` | `60` | `65.4 ± 0.4` | `[55.0, 75.0]` | bpm | ✅ |
| `wilmore_2001_heritage_hr_bp` | `H_HR_max` | `194` | `192.4 ± 0.6` | `[182.0, 202.0]` | bpm | ✅ |
| `wilmore_2001_heritage_hr_bp` | `Dynamic(adaptation.ant): VO2_max_scale_20wk` | `1.172` | `1.174 ± 0.004` | `[1.07, 1.28]` | fold_change | ✅ |
| `wilmore_2001_heritage_hr_bp` | `Dynamic(main.ant): HR_50W_pre` | `114.9` | `120.2 ± 0.8` | `[105.0, 135.0]` | bpm | ✅ |
| `wood_2016_masters_vs_active` | `Prior(VO2max_rel, all, middle_aged, endurance_trained)` | `48.88` | `55.0 ± 2.5` | `[37.0, 73.0]` | mL/kg/min | ✅ |
| `yeo_2008_train_low_glycogen` | `Dynamic(adaptation.ant): Yeo2008_Low_over_High_Vv_mito_ratio` | `0.9713` | `1.15 ± 0.05` | `[1.04, 1.3]` | ratio | 🎯 |

## 3. Structural & Mechanistic Invariance Constraints

| Paper | Constraint ID | Observed | Status |
| :--- | :--- | :--- | :---: |
| `bellinger_2020_overreaching_oxidative` | `bellinger_2020_for_attenuates_oxidative_capacity_vs_af` | AF_HVTr=1.056x vs FOR_HVTr=1.038x | ✅ |
| `bergman_1999_training_lactate_kinetics` | `training_lowers_lactate_at_both_absolute_and_relative_65pct` | Pre(150W)=8.30 mM -> Post ABT(150W)=2.86 mM, Post RLT(135.3W)=6.73 mM | ✅ |
| `botella_2025_mict_vs_sit_individual` | `botella_2025_mict_volume_vs_sit_fast_fiber_specificity` | MICT Vv_mito=1.224x vs SIT Vv_mito=1.101x; SIT Fast_V_mito=1.140x vs Slow_V_mito=1.087x | ✅ |
| `cardinale_2021_elite_intensified` | `cardinale_2021_mito_content_vs_respiration_decoupling` | Vv_mito=1.087x, AeroCap=1.117x, VO2max=0.984x, TT30=0.986x | 🎯 |
| `casey_1996_creatine_sprint_atp` | `creatine_pool_spares_atp_and_boosts_sprint_output` | dATP: 0.157->0.099 mM, end PCr: 6.7->11.0 mM, ForceInt: 0.3776->0.3827 | ✅ |
| `dohlmann_2018_hit_intrinsic_mito` | `dohlmann_2018_low_volume_hit_preserves_q_mito` | VO2=1.128x, AeroCap=1.202x, Vv_mito=1.220x, Q_mito=0.967 | ✅ |
| `filipas_2022_pyramidal_vs_polarized` | `pyr_to_pol_beats_constant_and_reverse` | VO2 fold: PYR=1.030, POL=1.039, PYR->POL=1.037, POL->PYR=1.036 / MaintPwr fold: PYR=1.017, POL=1.001, PYR->POL=1.003, POL->PYR=1.018 | 🎯 |
| `filipas_2022_pyramidal_vs_polarized` | `pol_plateaus_while_pyr_to_pol_surges_second_half` | Mid->Post VO2 fold: PYR->POL=1.016 vs POL=1.001 (diff=+0.014) | 🎯 |
| `flockhart_2021_excessive_hiit` | `flockhart_2021_excessive_hiit_mito_impairment_and_rebound` | AeroCap: LT=1.016x -> MT=1.038x -> ET=0.693x -> RE=1.068x; ET_OT=0.726 (AddScope=1.82x vs Ceil=2.65x BMR) | ✅ |
| `granata_2016_sit_vs_hiit_mict` | `granata_2016_sit_upward_q_mito_dissociation` | SIT_AeroCap=0.940x, STCT_AeroCap=1.095x, SIT_Q_mito=1.018 | 🎯 |
| `granata_2016_volume_phases` | `volume_overload_and_rapid_taper_reversal` | NVT=1.148x -> HVT=1.475x -> RVT=1.221x | ✅ |
| `gunnarsson_2019_trained_sprints` | `sprints_required_to_adapt_fast_fibers_in_trained_subjects` | Group C Fast=0.996x, Vv_mito=1.057x; Group C+S Fast=1.103x (+10.3%), Vv_mito=1.108x | ✅ |
| `haseler_1999_fio2_pcr_recovery` | `fio2_monotonic_pcr_recovery_ordering` | tau_PCr: hyperoxia=24.6s < normoxia=30.2s < hypoxia=41.0s | ✅ |
| `hausswirth_2014_overreaching_sleep` | `hausswirth_2014_for_sleep_drop_and_taper_rebound` | Sleep_eff: Base=0.8696 -> Overload=0.8510 -> Taper=0.8742 | ✅ |
| `henriksson_1977_mito_timecourse` | `fast_mito_decay_vs_slow_vo2max_detraining_dissociation` | After 6 wk detrain: legs_Vv_mito=1.026x, VO2_max=1.123x | ✅ |
| `hickson_1980_concurrent_interference` | `hickson_1980_asymmetric_interference` | 1RM gain: S=+58.3% vs S+E=+39.5%; VO2max fold: E=1.238 vs S+E=1.237 | ✅ |
| `hoppeler_1985_mito_morphometry` | `global_athlete_mito_scale_uniform_propagation` | 1.400x in M, M_legs, M_lower_back, M_upper_back, M_arms; Δ(Slow/Fast) = 0.0 | ✅ |
| `hoppeler_1985_mito_morphometry` | `training_mito_volume_increases_maintained_aerobic_capacity` | LegFreshness 0.32 -> 0.45 (+0.13), LegLac 8.13 -> 5.96 mM | ✅ |
| `howald_1985_fiber_ultrastructure` | `high_intensity_endurance_adapts_both_slow_and_fast_pools` | Legs Slow=1.382x, Legs Fast=1.559x, Arms=1.000x | ✅ |
| `jacobs_2013_mito_quality_tiers` | `jacobs_2013_elite_exceeds_active_in_quantity_and_quality` | Elite/Active V_mito=1.435x, Q_mito=1.216x | ✅ |
| `jeppesen_2006_mito_myopathy_training` | `jeppesen_2006_12wk_biogenesis_and_8wk_deconditioning_reversal` | Q_mito_12wk=1.000, Vv_12wk=1.471x -> Decond_8wk=1.097x | ✅ |
| `jones_2008_31p_mrs_critical_power` | `critical_power_phosphate_steady_state_bifurcation` | <CP: 82.0% -> 76.8% / >CP: 56.1% -> 39.4% | ✅ |
| `killer_2017_intensified_sleep` | `killer_2017_intensified_training_sleep_efficiency_drop` | Sleep_eff delta = -1.68 pp | ✅ |
| `luthi_1986_resistance_hypertrophy` | `hypertrophy_dilutes_mitochondrial_volume_density` | CSA=1.108x (+10.8%), V_mito_abs=1.000x, Vv_mito=0.902x (-9.8%) | ✅ |
| `mannion_1997_erector_spinae` | `postural_to_limb_hierarchy` | M_lower_back_alpha_slow=0.72 > M_upper_back_alpha_slow=0.55 > M_legs_alpha_slow=0.50 > M_arms_alpha_slow=0.42 | ✅ |
| `moesgaard_2026_individual_hypertrophy` | `moesgaard_2026_fast_over_slow_hypertrophy_and_smaller_baseline_fiber_gain` | n=23 individuals: MHC-II=1.215x vs MHC-I=1.158x, r(Pre_CSA, Gain)=-0.897 | ✅ |
| `pataky_2025_hiit_vs_rt_individual` | `pataky_2025_individual_baseline_inverse_gain_and_modality_divergence` | r(Pre, Gain)=-0.994, HIIT_mito=1.371x, RT_CSA=1.170x, RT_Vv_mito=0.855x | ✅ |
| `paulsen_2014_antioxidants_mito` | `paulsen_2014_antioxidants_blunt_mito_not_vo2max` | VitC+E/Placebo Vv_mito gain ratio=0.383, /dVO2/=0.0005 | ✅ |
| `pontzer_2019_sustained_metabolic_scope` | `pontzer_2019_elite_vs_untrained_20h_budget_and_overtraining_inversion` | 20h/wk: Elite Peak_OT=0.00 vs Untrained Scope=3.10x > Ceil=2.51x; Paul 8wk: Ambitious(VO2=1.135x, Bench=1.365x) > Overtrained(VO2=0.951x, Bench=1.294x) | ✅ |
| `ronnestad_2025_mit_vs_hit_block` | `mit_beats_hit_on_po4mmol_and_both_improve` | VO2 fold: MIT=0.991, HIT=0.988 / MaintPwr fold: MIT=1.009, HIT=0.961 | 🎯 |
| `sahlin_1987_step_phosphates_lactate` | `progressive_pcr_depletion_and_lactate_across_steps` | PCr: 23.43 -> 19.27 -> 9.71 mM; Lac_m: 2.40 -> 9.55 -> 24.20 mM; Lac_b: 1.74 -> 4.87 -> 12.62 mM | ✅ |
| `saner_2021_sleep_restriction_mito` | `saner_2021_sr_impairs_q_mito_and_hiie_rescues` | legs_Q_mito fold: NS=1.000, SR=1.000, SR+EX=0.990, SR+EX-SR=-0.010 | 🎯 |
| `schwerzmann_1989_mito_oxidative_capacity` | `intrinsic_mito_unit_invariance_across_all_muscles` | spread = 0 (v_mito=14.0, Km_ADP=0.03, Km_Pi=2.0) | ✅ |
| `schytz_2024_cristae_invariance` | `human_cohort_mitochondrial_hierarchy_and_elite_saturation` | Hierarchy 1.00 < 1.15 < 1.45 < 1.65; 6-wk Hoppeler gain: UT=1.427x (+42.7%), Elite=0.873x (-12.7%) | ✅ |
| `scribbans_2014_recreational_lvhit` | `lvhit_4min_increases_vo2_mito_and_capillaries` | LVHIT_VO2_fold=1.0455, LVHIT_legs_Vv_mito_fold=0.9568, LVHIT_legs_Cap_fold=1.0028 | 🎯 |
| `seaborne_2018_individual_retraining` | `seaborne_2018_every_individual_loading_unloading_reloading_sawtooth` | 7/7 completers follow 1.0 < Detrain (1.076x) < Train (1.092x) < Retrain (1.162x) | ✅ |
| `skein_2011_sleep_deprivation_glycogen` | `skein_2011_sleep_deprivation_impairs_day2_glycogen` | Day-2 Glycogen ratio (SDEP2/CONT2) = 1.000 | 🎯 |
| `stoggl_2014_polarized_vs_threshold` | `polarized_beats_threshold_hiit_and_hvt` | VO2peak fold: POL=1.073, HIIT=1.039, THR=0.987, HVT=0.987 / V/P4 fold: POL=1.039, HIIT=1.001, THR=1.019, HVT=1.034 | ✅ |
| `sylta_2016_hit_periodization` | `hit_order_effect_small_at_matched_load` | VO2 fold: INC=1.067, DEC=1.050, MIX=1.059 (/INC-DEC/=0.018) / MaintPwr fold: INC=1.052, DEC=1.069, MIX=1.059 (/INC-DEC/=0.017) | ✅ |
| `timmons_1998_dca_pdh_activation` | `dca_spares_early_pcr_and_lactate_then_converges` | Early dPCr 13.58->11.56 mM, dLac 11.47->8.42 mM; 8min dPCr 16.35 vs 16.31 mM | ✅ |
| `wilmore_2001_heritage_hr_bp` | `submaximal_50w_hr_reduction_after_endurance_training` | HR@50W: 114.9 -> 104.3 bpm (-10.6 bpm) | ✅ |
| `wilmore_2001_heritage_hr_bp` | `resting_hr_decoupled_from_vo2max_gain` | ΔHR_rest=-1.1 bpm, VO2_max_scale=1.172x | ✅ |
| `yeo_2008_train_low_glycogen` | `yeo_2008_train_low_enhances_mito_biogenesis` | Train-Low / Train-High Vv_mito fold ratio = 0.971 | 🎯 |
