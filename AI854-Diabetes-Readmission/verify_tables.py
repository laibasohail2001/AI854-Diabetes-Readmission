import pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss

df = pd.read_csv("results/saved_predictions.csv")
y = df["y_true"].to_numpy()

for name, col in [
    ("LR raw", "lr_raw"),
    ("LR + Platt", "lr_platt"),
    ("HGB raw", "hgb_raw"),
    ("HGB + Platt", "hgb_platt"),
]:
    p = df[col].to_numpy()
    print(f"{name:12s} | ROC-AUC={roc_auc_score(y,p):.4f} | "
          f"PR-AUC={average_precision_score(y,p):.4f} | Brier={brier_score_loss(y,p):.5f}")
