"""
download_benchmarks.py

The RTPTorrent dataset (Mattis et al., 2020) is distributed as an archive and is
not downloaded automatically by this project. This script checks that the
required raw files are in place and explains how to obtain them.

Steps:
  1. Download the RTPTorrent archive (see Mattis et al., 2020, MSR '20).
  2. Copy the per-project test-result CSVs to:
        data/raw/cloudify.csv
        data/raw/graylog.csv
  3. Run the pipeline:
        python src/data/parse_build_logs.py --input data/raw/cloudify.csv --output data/processed/cloudify_clean.csv
        python src/data/parse_build_logs.py --input data/raw/graylog.csv  --output data/processed/graylog_clean.csv
        python src/features/extract_features.py --input data/processed/cloudify_clean.csv --output data/processed/cloudify_features.csv
        python src/features/extract_features.py --input data/processed/graylog_clean.csv  --output data/processed/graylog_features.csv
        python src/models/evaluate_prioritizer.py
        python src/models/explain_model.py
        python src/models/evaluate_generalization.py
        python generate_ch4_figures.py
"""

from __future__ import annotations

from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
RAW_DIR = DATA_DIR / "raw"
REQUIRED = ["cloudify.csv", "graylog.csv"]


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    missing = [name for name in REQUIRED if not (RAW_DIR / name).exists()]
    if missing:
        print("Missing raw RTPTorrent files in", RAW_DIR)
        for name in missing:
            print("  -", name)
        print("Download the RTPTorrent archive (Mattis et al., 2020) and copy the files above.")
    else:
        print("All raw RTPTorrent files found in", RAW_DIR)


if __name__ == "__main__":
    main()
