# `F-06` — Machine-Guided Formulation of Geopolymer Concrete from Fly-Ash & Red-Mud Waste

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Materials & Corrosion | **Tier:** Experimental | **Priority Score:** 7.62/10 (Rank #53)  
> **Contribution Class:** `Research Audit (Leakage Exposure)` | **Data Provenance:** `synthetic_multi_study_dataset`

## Engineering Problem
Coal thermal power plants (fly ash) and alumina refineries (red mud) generate millions of tonnes of alkaline industrial waste in India, while Portland cement accounts for ~7–8% of global CO₂ emissions.

## Scope & Implementation Summary
Leave-One-Study-Out (LOSO) grouped cross-validation benchmark exposing optimistic random-split data leakage in ML compressive-strength prediction for fly-ash/red-mud geopolymer waste formulations.

## Mathematical Model & Governing Equations
- Leakage gap: $\Delta R^2_{leak} = R^2_{random\text{-}CV} - R^2_{LOSO\text{-}group\text{-}CV}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/geopolymer-loso-optimizer.git
cd geopolymer-loso-optimizer
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m geopolymer_loso.cli --out-dir results
```

## Repository Layout
```text
geopolymer-loso-optimizer/
├── src/geopolymer_loso/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Kaufman, S., et al. (2012). Leakage in data mining. *ACM TKDD*, 6(4), 1-21.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/geopolymer-loso-optimizer`.
