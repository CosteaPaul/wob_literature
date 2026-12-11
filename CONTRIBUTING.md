# Contributing & Disputing Papers (`wob_literature`)

This repository is the **empirical courtroom** for `wob_human_physiology`.

## Found an Extraction Error or Confounder in a Paper?
Open an issue or PR directly in this repository:
1. Cite the exact Table / Figure / Methods paragraph in `paper.md` and `numbers.yaml`.
2. If a study has methodological issues or unmodeled confounders, set `study_quality: {confidence: "low" | "trash", caveat: "..."}` rather than deleting the record.
3. Never commit `.pdf` files, microscopy binaries, `.ant` models, or `priors.yaml` files—`wob-lit lint` rejects them automatically so this repository scales cleanly to 100k+ papers.

## Adding a Paper That Breaks the Current Model
If a solid empirical study genuinely contradicts the current `wob_human_physiology` ODEs:
- **Do not** widen confidence intervals to fake a green check.
- Set `model_discrepancy: {status: "open", notes: "..."}` in `numbers.yaml` so `wob-lit` tracks it openly on [`REPORT.md`](./REPORT.md) as a mechanistic compression target.

## Contributor License Grant
By submitting a pull request, patch, or other contribution to this repository, you certify that you have the legal right to submit the contribution (e.g., it is your original work and does not encumber third-party or employer IP) and you grant **Paul Costea** (`CosteaPaul`) a perpetual, worldwide, irrevocable, royalty-free, sublicensable license to use, modify, distribute, and re-license your contribution under both the **GNU AGPLv3** and any alternative **commercial or proprietary licenses**.

