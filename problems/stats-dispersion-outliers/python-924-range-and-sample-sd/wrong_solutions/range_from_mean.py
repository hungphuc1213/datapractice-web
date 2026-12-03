# Expected verdict: WA
# Bug: Computes the range as max − mean
# Bug (vi): Tính range bằng max − mean
import numpy as np
import pandas as pd


def solve(daily_units):
    g = daily_units.groupby("product")["units"]
    out = pd.DataFrame({
        "range_units": (g.max() - g.mean()).round(0),
        "sample_sd": g.std(ddof=1).round(2),
        "population_sd": g.std(ddof=0).round(2),
    }).reset_index()
    return out.sort_values("product")
