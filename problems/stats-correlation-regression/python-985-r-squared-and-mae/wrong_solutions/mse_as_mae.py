# Expected verdict: WA
# Bug: Reports the mean squared error as the MAE
# Bug (vi): Báo cáo mean squared error thay cho MAE
import numpy as np
import pandas as pd


def solve(campaigns):
    rows = []
    for region, g in campaigns.groupby("region"):
        slope, intercept = np.polyfit(g["budget_m"], g["revenue_m"], 1)
        pred = intercept + slope * g["budget_m"]
        res = g["revenue_m"] - pred
        ss_res = (res ** 2).sum()
        ss_tot = ((g["revenue_m"] - g["revenue_m"].mean()) ** 2).sum()
        rows.append({"region": region, "slope": round(slope, 3), "intercept": round(intercept, 2),
                     "r_squared": round(1 - ss_res / ss_tot, 3), "mae": round((res ** 2).mean(), 2)})
    return pd.DataFrame(rows).sort_values("region")
