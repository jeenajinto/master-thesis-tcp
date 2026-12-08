# Thesis Proposal: Machine Learning for Test Case Prioritization in Continuous Integration

## 1. Motivation

Modern software projects rely heavily on large automated test suites executed in continuous integration (CI) pipelines. As codebases grow, the time required to run all tests increases, leading to longer feedback cycles and reduced developer productivity. Test Case Prioritization (TCP) aims to reorder tests so that the most valuable ones run earlier, maximizing early fault detection while respecting time and resource constraints.

This project explores machine learning-based regression and ranking approaches for TCP, with the goal of learning which test cases are more likely to expose failures early in a build lifecycle.

## 2. Research Question

How can supervised machine learning models predict the relative priority of test cases using build metadata, historical execution outcomes, and code-level signals, and how do these approaches compare against simple baselines such as random ordering, fastest-first ordering, and relevance-first heuristics?

## 3. Objectives

- Build a reproducible pipeline for collecting and preprocessing build/test data.
- Extract informative features from historical test executions and build metadata.
- Train and evaluate baseline and machine learning models for test prioritization.
- Compare methods using ranking-aware metrics such as APFD, APFDc, and TTF.
- Present the results in a structured and reproducible experimental workflow.

## 4. Proposed Methodology

### 4.1 Data Collection

The project will use benchmark build logs and test execution artifacts stored under `data/raw/`. Raw artifacts are ingested and transformed into per-build intermediate records under `data/interim/` and feature matrices under `data/processed/`.

### 4.2 Feature Engineering

Candidate features include:

- Test execution history and pass/fail rates
- Previous failure frequency
- Test duration and historical runtime
- Code churn or file coverage related to recent changes
- Build metadata such as commit context, branch, and environment
- Time-based trends across builds

### 4.3 Modeling Approaches

The study will evaluate multiple learning paradigms:

- Baseline heuristics: random, fastest-first, and relevance-first
- Regression models to estimate failure likelihood or utility scores
- Ranking models to directly optimize the ordering of tests per build
- Tree-based ensemble methods such as LightGBM and XGBoost

### 4.4 Evaluation

The experimental evaluation will focus on:

- Average Percentage of Faults Detected (APFD)
- APFDc for cost-aware prioritization
- Time to First Failure (TTF)

These metrics capture both effectiveness and efficiency of the prioritization strategy.

## 5. Expected Contributions

This project contributes a reusable Python-based research workflow for ML-driven TCP, combining data processing, feature engineering, model training, and evaluation in a consistent project template suitable for a thesis or applied ML study.

## 6. Project Structure

The repository is organized as follows:

- `data/raw/`: downloaded raw benchmark archives
- `data/interim/`: parsed per-build log data
- `data/processed/`: train/test feature matrices
- `notebooks/`: exploratory analysis and data inspection
- `src/data/`: ingestion and parsing scripts
- `src/features/`: feature engineering utilities
- `src/models/`: baseline and ranking model implementations
- `src/evaluation/`: scoring functions and metrics
- `docs/thesis_proposal.md`: proposal document

## 7. Timeline

1. Data acquisition and repository setup
2. Parsing and exploratory data analysis
3. Feature extraction and baseline modeling
4. ML model experimentation and tuning
5. Evaluation and comparison
6. Thesis writing and final analysis

## 8. Risks and Limitations

- Availability and quality of public benchmark datasets
- Missing or inconsistent metadata in historical logs
- Class imbalance between failing and passing test cases
- Difficulty generalizing across different project/build contexts

## 9. Conclusion

The proposed project investigates whether machine learning can improve early fault detection in CI through test case prioritization. By combining historical test data, feature engineering, and ranking-oriented evaluation, the work aims to provide a practical and academically grounded approach to the TCP problem.
