# master-thesis-tcp

This repository contains a machine learning project for Test Case Prioritization (TCP) in continuous integration pipelines.

## Project structure

- `data/raw/` — downloaded raw benchmark archives
- `data/interim/` — parsed build logs
- `data/processed/` — feature matrices and train/test splits
- `notebooks/` — exploratory notebook(s)
- `src/data/` — download and log parsing utilities
- `src/features/` — feature extraction logic
- `src/models/` — baseline and ranking models
- `src/evaluation/` — evaluation metrics
- `docs/thesis_proposal.md` — proposal document

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Typical workflow

1. Download benchmark data into `data/raw/`
2. Parse build logs into `data/interim/`
3. Extract features into `data/processed/`
4. Train and compare baseline and ML models
5. Evaluate using APFD, APFDc, and TTF

## Notes

This scaffold is intentionally structured for a thesis project and can be expanded with real benchmark data and model training scripts.

## Data Management

Raw benchmark data should be placed in the `data/raw/` directory. This data will remain untouched by the processing pipeline to ensure integrity and reproducibility. Processed and interim data will be tracked and versioned, allowing for a clear lineage from raw data to final features used in modeling.