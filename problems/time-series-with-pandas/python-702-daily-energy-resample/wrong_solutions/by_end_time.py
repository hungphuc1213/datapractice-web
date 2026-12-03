# Expected verdict: WA
# Bug: Uses end_time -> sessions crossing midnight land on the next day
# Bug (vi): Dùng end_time -> phiên qua nửa đêm rơi vào ngày hôm sau
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = charging_sessions.set_index("end_time")["energy_kwh"].resample("D").sum()
    out = daily.round(2).reset_index()
    out["date"] = out["end_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh"]]
