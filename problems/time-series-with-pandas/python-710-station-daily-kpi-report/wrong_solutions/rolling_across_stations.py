# Expected verdict: WA
# Bug: Rolling window without groupby -> the first days of a station include the previous station's last days
# Bug (vi): Cửa sổ rolling không groupby -> những ngày đầu của một trạm lẫn các ngày cuối của trạm trước
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    energy = charging_sessions.groupby([charging_sessions["station_id"], day])["energy_kwh"].sum()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([stations["station_id"].sort_values(), days], names=["station_id", "day"])
    d = energy.reindex(grid, fill_value=0).rename("energy_kwh").reset_index()
    d["rolling_7d"] = d["energy_kwh"].rolling(7, min_periods=1).sum()
    best = d.groupby("station_id")["energy_kwh"].idxmax()
    d["is_best_day"] = d.index.isin(best.values) & (d.groupby("station_id")["energy_kwh"].transform("max") > 0)
    d["energy_kwh"] = d["energy_kwh"].round(2)
    d["rolling_7d"] = d["rolling_7d"].round(2)
    d["date"] = d["day"].dt.strftime("%Y-%m-%d")
    return d[["station_id", "date", "energy_kwh", "rolling_7d", "is_best_day"]]
