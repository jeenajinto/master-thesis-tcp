"""Local TreeSHAP statistics reported in Section 4.3.2."""
import sys
from pathlib import Path
import pandas as pd
import shap

sys.path.append(str(Path(__file__).resolve().parents[2]))
from src.models.splits import chronological_split
from src.models.ranker import FEATURE_COLS, train_lambdamart_ranker

df = pd.read_csv("data/processed/cloudify_features.csv")
train_df, test_df, _, _ = chronological_split(df)
ranker = train_lambdamart_ranker(train_df)
sv = pd.DataFrame(shap.TreeExplainer(ranker).shap_values(test_df[FEATURE_COLS]),
                  columns=FEATURE_COLS, index=test_df.index)

streak = test_df["consecutive_passes"]
for label, mask in [("unseen (-1)", streak == -1), ("0-2", streak.between(0, 2)), (">40", streak > 40)]:
    s = sv.loc[mask, "consecutive_passes"]
    print(f"streak {label}: n={mask.sum()}, median={s.median():.2f}, IQR=[{s.quantile(.25):.2f}, {s.quantile(.75):.2f}]")

dur = test_df["mean_duration_last5"]
lo, hi = dur.quantile(.25), dur.quantile(.75)
print(f"duration <= {lo:.3f}s: median SHAP {sv.loc[dur <= lo, 'mean_duration_last5'].median():.2f}")
print(f"duration >= {hi:.3f}s: median SHAP {sv.loc[dur >= hi, 'mean_duration_last5'].median():.2f}")
