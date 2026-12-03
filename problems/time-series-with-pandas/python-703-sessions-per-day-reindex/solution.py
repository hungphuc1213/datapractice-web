import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    counts = charging_sessions.groupby([charging_sessions["station_id"], day]).size()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([stations["station_id"].sort_values(), days], names=["station_id", "start_time"])
    out = counts.reindex(grid, fill_value=0).rename("sessions").reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["station_id", "date", "sessions"]]
