# Expected verdict: WA
# Bug: No full grid -> missing days and the 7-row window spans more than 7 days
# Bug (vi): Không dựng lưới đầy đủ -> thiếu ngày và cửa sổ 7 dòng trải dài hơn 7 ngày
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    d = charging_sessions.groupby([charging_sessions["station_id"], day.rename("day")])["energy_kwh"].sum().reset_index()
    d["rolling_7d"] = d.groupby("station_id")["energy_kwh"].transform(lambda s: s.rolling(7, min_periods=1).sum())
    best = d.groupby("station_id")["energy_kwh"].idxmax()
    d["is_best_day"] = d.index.isin(best.values)
    d["energy_kwh"] = d["energy_kwh"].round(2)
    d["rolling_7d"] = d["rolling_7d"].round(2)
    d["date"] = d["day"].dt.strftime("%Y-%m-%d")
    return d[["station_id", "date", "energy_kwh", "rolling_7d", "is_best_day"]]
