# opticare-xai-c

Control script and recorded output belonging to the audit of Manuscript C in the same research line (see `opticare-xai-a`).

Authors: Chatchai Tritham, Chattabhorn Tritham, Supaphorn Akkapin and Pichitpong Soontornpipit.

## What this repository is, and is not

`experiment.py` is a short exact-arithmetic and public-dataset control, not an implementation of the method proposed in the manuscript. It checks (i) that a single observed choice leaves a counterfactual utility contrast spanning the full target range [-1, 1] on a 51-point grid, (ii) by exhaustive enumeration, that pairwise-independent distributions on four distinct binary outcomes give a triple-event probability between 0 and 1/4, and (iii) descriptive accuracy and Brier score of a logistic regression on the public scikit-learn breast-cancer dataset, split by a constructed feature partition. The same script is used in the audits of Manuscripts B and C, so this repository and `opticare-xai-b` hold identical code. Method-specific code for Manuscript C is not part of this release.

## Contents

| File | Purpose |
|---|---|
| `experiment.py` | The control script (writes `results.json` in the working directory) |
| `results.json`, `execution.log` | Output of the reference run |

## Running

Python 3 with NumPy and scikit-learn (the reference run used scikit-learn 1.8.0 and NumPy 2.3.5): `python experiment.py`. Expected output matches `results.json`; floating-point values in the last digits may differ by platform and library version.

## Status

Research prototype. The inputs are constructed or public benchmark instances; nothing here is clinically validated, and no result should be read as evidence of operational performance. Archived evidence packages are not redistributed in this repository.

## Licence

MIT, see `LICENSE`.
