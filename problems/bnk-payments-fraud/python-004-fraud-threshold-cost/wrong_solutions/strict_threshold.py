# Expected verdict: WA
# Bug: Uses > instead of ≥, so a score equal to the threshold escapes
# Bug (vi): Dùng > thay vì ≥ nên điểm đúng bằng ngưỡng bị lọt
import numpy as np
import pandas as pd


def solve(payments, settings):
    cost = settings["review_cost"].iloc[0]
    rows = []
    for t in (50, 70, 90):
        alert = payments["risk_score"] > t
        fraud = payments["is_fraud"] == 1
        hit = (alert & fraud).sum()
        missed = payments.loc[~alert & fraud, "amount"].sum()
        rows.append({"threshold": t, "alerts": int(alert.sum()), "precision_pct": round(hit / alert.sum() * 100, 2), "recall_pct": round(hit / fraud.sum() * 100, 2),
                     "missed_fraud": int(missed), "total_cost": int(missed + cost * alert.sum())})
    return pd.DataFrame(rows).sort_values("threshold")
