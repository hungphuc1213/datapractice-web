# Expected verdict: WA
# Bug: min_periods=1 -> the first 2 days get a partial average instead of NaN
# Bug (vi): min_periods=1 -> 2 ngày đầu có trung bình một phần thay vì NaN
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = charging_sessions.set_index("start_time")["energy_kwh"].resample("D").sum()
    out = pd.DataFrame({"energy_kwh": daily.round(2), "rolling_3d": daily.rolling(3, min_periods=1).mean().round(2)}).reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh", "rolling_3d"]]
