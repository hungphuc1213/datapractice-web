# Expected verdict: WA
# Bug: Checks <= 150 before < 80 -> no flight is ever labelled Budget
# Bug (vi): Kiểm tra <= 150 trước < 80 -> không chuyến nào được gắn Budget
import numpy as np
import pandas as pd


def solve(flights):
    pax = flights["passengers"].replace(0, np.nan)
    avg = flights["revenue_usd"] / pax
    out = flights[["flight_id", "passengers"]].copy()
    out["avg_fare"] = avg.round(2)
    out["fare_tier"] = np.select([flights["passengers"] == 0, avg <= 150, avg < 80], ["No passengers", "Standard", "Budget"], default="Premium")
    return out
