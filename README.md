> **🐝 Want to play around with the models & interactive biopsy explorers in your browser? Check out [webofbees.com](https://webofbees.com)** — explore the [Adaptation Apps & Individual Cohort Notebooks](https://webofbees.com/adaptations/) or launch a live Marimo sandbox with all 71 papers mounted.

# `wob_literature`

Self-contained executable literature dataset bank (`papers/<paper_id>/`) validating [`wob_human_physiology`](https://github.com/CosteaPaul/wob_human_physiology) via [`wob_testing_orchestration`](https://github.com/CosteaPaul/wob_testing_orchestration) (`wob-lit`).

## Structure

Every paper lives strictly inside `papers/<paper_id>/`:
- `paper.md` — Citation, verbatim abstract, and physiological context.
- `numbers.yaml` — Quantitative constraints (`reported_value`, `reported_se`, `confidence_interval`, `model_params`), optional `observations`, `cohort_baseline`, `training_program(s)`, `individual_participants`, `study_quality`, and optional `model_discrepancy`.
- `test_paper.py` — Executable checks (`run_checks()`, optional `run_structural_checks()`, optional `run_distributional_checks()`).
- `view_paper.py` *(optional)* — Interactive Marimo notebook for individual-participant datasets (`pataky_2025`, `botella_2025`, `moesgaard_2026`, `seaborne_2018`).

See [`REPORT.md`](./REPORT.md) for the auto-generated empirical scorecard against `wob_human_physiology`.

## Running Checks Locally

```bash
wob-lit lint .
wob-lit run . --report ./REPORT.md
```

## License

Copyright © Paul Costea (`CosteaPaul`).

Licensed under the **GNU Affero General Public License v3.0 (`AGPL-3.0-only`)** — see [`LICENSE`](./LICENSE). For commercial licensing inquiries, contact Paul Costea via [GitHub (`@CosteaPaul`)](https://github.com/CosteaPaul). See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for contributor licensing terms.

