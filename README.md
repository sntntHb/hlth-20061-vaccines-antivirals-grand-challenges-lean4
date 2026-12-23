# HLTH-20061: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20061: Vaccines and Antivirals, Combination Escape Bounds, Broad-Spectrum Coverage, and Stockpile Affordability

[![Verify Lean 4](https://github.com/sntntHb/hlth-20061-vaccines-antivirals-grand-challenges-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20061-vaccines-antivirals-grand-challenges-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25492359.svg)](https://doi.org/10.5281/zenodo.25492359)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20061** (Graciela Andrei, *"Vaccines and Antivirals: Grand Challenges and Great Opportunities"*, *Frontiers in Virology*, 2021, `doi:10.3389/fviro.2021.666548`).

## Verification
```bash
lean -o VaccinesAntiviralsResolution.olean VaccinesAntiviralsResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25492359`](https://doi.org/10.5281/zenodo.25492359)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25492358`](https://doi.org/10.5281/zenodo.25492358)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
