# Dynamic and Cost-Aware ML for Regression Test Case Prioritization

Code and results for the Master's thesis of Jeena George (Transport and
Telecommunication Institute, Riga; supervisor Prof. Dr.sc.ing. Dmitry Pavlyuk).

A LightGBM LambdaMART ranker orders the tests of each CI build using five
features computed only from earlier builds. A cost step divides each test's
risk score by its expected runtime. The approach is evaluated on two Java
projects from the RTPTorrent dataset (Mattis et al., 2020).

## Data

| Project | Role | Builds (Travis jobs) | Test executions | Failed runs |
|---|---|---|---|---|
| Cloudify | training and within-project evaluation | 5,206 | 295,132 | 701 (0.24%) |
| Graylog2 | unseen target project (no retraining) | 10,622 | 1,373,749 | 431 (0.03%) |

RTPTorrent rows are not stored in time order. Builds are therefore ordered by
Travis CI job ID, which Travis assigns in increasing order over time.

- `data/raw/cloudify.csv`: full Cloudify test results from RTPTorrent.
- `data/processed/graylog_clean.csv.gz`: cleaned Graylog2 test results.
- `data/literature/zotero_corpus.csv`: the 50 studies of the literature review.

## Method in short

- **Features (b < t):** `mean_duration_last5`, `hist_fail_rate_last5`,
  `hist_fail_rate_last10`, `consecutive_passes`, `recency`. Per-test history is
  updated only after the whole build has been scored. Unseen tests get defaults
  taken from earlier builds only.
- **Split:** chronological. Training uses all builds before the point where
  80% of failing builds have occurred (builds 1-2,949); testing uses the later
  builds (112 failing builds). See `src/models/splits.py`.
- **Model:** LightGBM `lambdarank`, 100 trees, 31 leaves, learning rate 0.05,
  seed 42, single-threaded and deterministic.
- **Cost step:** scores are rescaled to [0.01, 1.01] within each build and
  divided by (1 + min-max normalised duration).
- **Evaluation:** APFD and APFDc; Random and RFF averaged over 30 seeds;
  95% bootstrap confidence intervals; two-sided Wilcoxon signed-rank tests;
  per-build CPU latency after a 10-build warm-up.

## Reproduce all results

```bash
pip install -r requirements.txt

python src/data/parse_build_logs.py --input data/raw/cloudify.csv --output data/processed/cloudify_clean.csv
python src/features/extract_features.py --input data/processed/cloudify_clean.csv --output data/processed/cloudify_features.csv
python src/features/extract_features.py --input data/processed/graylog_clean.csv.gz --output data/processed/graylog_features.csv

python src/models/evaluate_prioritizer.py      # RQ1 -> reports/tables/table4_1, table4_2
python src/models/explain_model.py             # RQ2 -> reports/tables/table4_3
python src/models/local_shap.py                # RQ2 -> local SHAP statistics (Section 4.3.2)
python src/models/evaluate_generalization.py   # RQ3 -> reports/tables/table4_4

python generate_ch1_figures.py                 # Figs. 1.1-1.3
python generate_ch1_network.py                 # Fig. 1.4
python generate_ch2_figure.py                  # Fig. 2.1
python generate_ch3_figure.py                  # Fig. 3.1
python generate_ch4_figures.py                 # Figs. 4.1-4.4
python generate_ch5_figure.py                  # Fig. 5.1
python verify_literature_search.py             # recounts the literature search exports (Section 1.2.3)
```

All numbers are deterministic except latency, which depends on the computer.

## Main results

RQ1, Cloudify (112 failing test builds):

| Strategy | APFD | APFDc |
|---|---|---|
| Random (30 seeds) | 0.5141 | 0.5163 |
| Recent-Failure-First | 0.8585 | 0.8418 |
| Fastest-First | 0.1546 | 0.5753 |
| LTR, no cost step | 0.9630 | 0.8921 |
| LTR, cost-aware (proposed) | 0.9469 | 0.8975 |

Per-build latency: mean 2.02 ms, median 1.96 ms, P95 2.52 ms, max 3.31 ms.

RQ2: TreeSHAP shares are `mean_duration_last5` 53.9%, `consecutive_passes`
41.9%, `hist_fail_rate_last10` 2.7%, `recency` 1.2%, `hist_fail_rate_last5` 0.3%.

RQ3, Graylog2 without retraining (263 failing builds): LTR min-max
0.7568 / 0.7819, LTR log-duration 0.7551 / 0.7828, RFF 0.8148 / 0.8185,
Random 0.4934 / 0.5013 (APFD / APFDc).

## Repository layout

- `src/data/`: log cleaning (`parse_build_logs.py`) and raw-file check (`download_benchmarks.py`)
- `src/features/extract_features.py`: leak-free feature extraction
- `src/models/`: ranker, baselines, chronological split and the three experiment scripts
- `src/evaluation/metrics.py`: APFD and APFDc
- `reports/tables/`: result CSVs written by the experiment scripts
- `reports/figures/`: thesis figures drawn from those CSVs
