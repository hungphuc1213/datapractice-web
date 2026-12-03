# Expected verdict: WA
# Bug: Breaks ties with the alphabetically last method
# Bug (vi): Phá thế hòa bằng phương thức đứng cuối bảng chữ cái
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for region, g in orders.groupby("region"):
        top = g["payment"].mode().max()   # most frequent; ties -> alphabetically first
        rows.append({
            "region": region,
            "top_payment": top,
            "top_share_pct": round((g["payment"] == top).mean() * 100, 1),
            "median_rating": float(g["rating"].median()),
        })
    return pd.DataFrame(rows).sort_values("region")
