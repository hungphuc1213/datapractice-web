# Expected verdict: WA
# Bug: Uses ddof=0 for the sample SD too
# Bug (vi): Dùng ddof=0 cho cả SD mẫu
import numpy as np
import pandas as pd


def solve(daily_units):
    g = daily_units.groupby("product")["units"]
    out = pd.DataFrame({
        "range_units": g.max() - g.min(),
        "sample_sd": g.std(ddof=0).round(2),
        "population_sd": g.std(ddof=0).round(2),
    }).reset_index()
    return out.sort_values("product")
