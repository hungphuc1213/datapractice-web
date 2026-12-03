# Expected verdict: WA
# Bug: groupby skips empty days -> the window covers more than 3 calendar days
# Bug (vi): groupby bỏ qua ngày trống -> cửa sổ trải dài hơn 3 ngày lịch
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = charging_sessions.groupby(charging_sessions["start_time"].dt.normalize())["energy_kwh"].sum()
    out = pd.DataFrame({"energy_kwh": daily.round(2), "rolling_3d": daily.rolling(3).mean().round(2)}).reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh", "rolling_3d"]]
