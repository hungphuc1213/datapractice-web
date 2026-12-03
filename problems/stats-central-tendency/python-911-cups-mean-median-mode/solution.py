import numpy as np
import pandas as pd


def solve(daily_sales):
    g = daily_sales.groupby("store")["cups"]
    out = pd.DataFrame(
        {
            "mean_cups": g.mean().round(2),
            "median_cups": g.median(),
            "mode_cups": g.agg(lambda s: s.mode().min()),
        }
    ).reset_index()
    return out.sort_values("store")
