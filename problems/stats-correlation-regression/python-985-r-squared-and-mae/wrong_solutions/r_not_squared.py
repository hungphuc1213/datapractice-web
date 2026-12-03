# Expected verdict: WA
# Bug: Reports Pearson r instead of R²
# Bug (vi): Báo cáo Pearson r thay vì R²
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
                     "r_squared": round(g["budget_m"].corr(g["revenue_m"]), 3), "mae": round(res.abs().mean(), 2)})
    return pd.DataFrame(rows).sort_values("region")
