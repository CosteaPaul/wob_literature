# Maximal intermittent isometric knee extension

## Verbatim Abstract

See [PubMed](https://pubmed.ncbi.nlm.nih.gov/20360422/).

## Calibration and forward check

Use only the maximal trial (Methods, Results and Fig. 1, pp. 800-802).
Screen against one reported spread, not a confidence interval. Figure 1
uses SD bars. The 44 s primary response and slow component on p. 802
belong to the separate submaximal trial, not this 38 s all-out fit.

At CK equilibrium, ADP/ATP is proportional to Cr/PCr. With resting
Cr/PCr = 0.375, measured residual PCr fraction 0.21 and Pi fold
3.64 imply a reaction quotient fold of
`3.64 * (0.375 + 0.79) / (0.375 * 0.21) = 53.85`.
For force fraction `1 / (1 + (fold - 1) / K)`, the observed `100 / 213`
gives `K = 46.77`, rounded to 47. This conditional calibration assumes
constant CK equilibrium despite pH changes, uses group means rather than
individual ratios and transfers an isometric response to fixed cadence.

The forward replay does **not** prescribe end metabolites. Use full leg
drive and zero external work. Average force over each 3 s contraction,
using measured peak force as a proxy for fresh force capacity. Sample
metabolites once per 5 s cycle, assuming contraction end because exact
acquisition phase is uncertain. Normalize each to its own resting baseline.
Average all three outcomes over the final six contractions. Fit PCr across
all 60 samples to `100 - amplitude * (1 - exp(-t/tau))` with time in seconds.
Amplitude and endpoint are correlated, not independent observations.
Figure 1C open circles are total Pi; the filled component is already included.
Force here is an in-sample consistency check, not independent validation.
With closed-loop reference pools, converting 79% of 31 mM PCr to Pi at
constant ATP would add 24.49 mM to 3.41 mM Pi (818% of baseline). The
reported relative Pi rise would instead imply only 9.00 mM added. These
absolute values are model assumptions, not concentrations measured here.
