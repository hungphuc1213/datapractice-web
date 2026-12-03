# Expected verdict: WA
# Bug: No 'No passengers' rule -> cancelled flights fall into the default 'Premium'
# Bug (vi): Thiếu quy tắc 'No passengers' -> chuyến bị hủy rơi vào mặc định 'Premium'
import numpy as np
import pandas as pd


def solve(flights):
    pax = flights["passengers"].replace(0, np.nan)
    avg = flights["revenue_usd"] / pax
    out = flights[["flight_id", "passengers"]].copy()
    out["avg_fare"] = avg.round(2)
    out["fare_tier"] = np.select([avg < 80, avg <= 150], ["Budget", "Standard"], default="Premium")
    return out
