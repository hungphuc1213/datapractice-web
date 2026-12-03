import numpy as np
import pandas as pd


def solve(flights):
    pax = flights["passengers"].replace(0, np.nan)
    avg = flights["revenue_usd"] / pax
    conditions = [flights["passengers"] == 0, avg < 80, avg <= 150]
    out = flights[["flight_id", "passengers"]].copy()
    out["avg_fare"] = avg.round(2)
    out["fare_tier"] = np.select(conditions, ["No passengers", "Budget", "Standard"], default="Premium")
    return out
