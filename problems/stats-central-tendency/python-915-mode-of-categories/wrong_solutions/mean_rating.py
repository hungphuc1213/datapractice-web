# Expected verdict: WA
# Bug: Reports the mean rating instead of the median
# Bug (vi): Báo cáo mean rating thay vì median
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for region, g in orders.groupby("region"):
        top = g["payment"].mode().min()   # most frequent; ties -> alphabetically first
        rows.append({
            "region": region,
            "top_payment": top,
            "top_share_pct": round((g["payment"] == top).mean() * 100, 1),
            "median_rating": round(float(g["rating"].mean()), 1),
        })
    return pd.DataFrame(rows).sort_values("region")
