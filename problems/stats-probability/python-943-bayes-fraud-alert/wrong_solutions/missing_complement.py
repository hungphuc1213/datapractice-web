# Expected verdict: WA
# Bug: P(alert) uses false_positive_rate × fraud_rate instead of × (1 − fraud_rate)
# Bug (vi): P(cảnh báo) dùng false_positive_rate × fraud_rate thay vì × (1 − fraud_rate)
import numpy as np
import pandas as pd


def solve(alert_models):
    df = alert_models.copy()
    p_alert = df["sensitivity"] * df["fraud_rate"] + df["false_positive_rate"] * df["fraud_rate"]
    out = pd.DataFrame({"model": df["model"], "alert_rate_pct": (p_alert * 100).round(3),
                        "precision_pct": (df["sensitivity"] * df["fraud_rate"] / p_alert * 100).round(2),
                        "alerts_per_10k": (p_alert * 10000).round(1)})
    return out.sort_values(["precision_pct", "model"], ascending=[False, True])
