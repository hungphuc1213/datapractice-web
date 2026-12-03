# Expected verdict: WA
# Bug: Picks the element at position n // 2 of the sorted values -> wrong median when the number of days is even
# Bug (vi): Lấy phần tử ở vị trí n // 2 của dãy đã sắp -> sai trung vị khi số ngày chẵn
import numpy as np
import pandas as pd


def solve(daily_sales):
    g = daily_sales.groupby("store")["cups"]
    out = pd.DataFrame(
        {
            "mean_cups": g.mean().round(2),
            "median_cups": g.agg(lambda s: s.sort_values().iloc[len(s) // 2]),
            "mode_cups": g.agg(lambda s: s.mode().min()),
        }
    ).reset_index()
    return out.sort_values("store")
