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
    out = pd.DataFrame(rows).sort_values("_abs", ascending=False)
    return out[["metric", "r", "strength"]]
