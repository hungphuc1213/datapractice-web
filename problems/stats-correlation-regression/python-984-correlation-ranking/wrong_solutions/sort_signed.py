# Expected verdict: WA
# Bug: Sorts by r instead of |r|, so strong negative correlations end up last
# Bug (vi): Sắp xếp theo r thay vì |r|, nên tương quan âm mạnh bị xếp cuối
import numpy as np
import pandas as pd


def solve(weekly):
    rows = []
    for col in ["visits", "ad_spend_m", "discount_pct", "avg_rating"]:
        r = weekly[col].corr(weekly["revenue_m"])
        a = abs(r)
        rows.append({"metric": col, "r": round(r, 3),
                     "strength": "strong" if a >= 0.7 else "moderate" if a >= 0.4 else "weak",
                     "_abs": a})
    out = pd.DataFrame(rows).sort_values("r", ascending=False)
    return out[["metric", "r", "strength"]]
