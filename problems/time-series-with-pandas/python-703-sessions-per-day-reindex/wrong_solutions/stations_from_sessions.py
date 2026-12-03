# Expected verdict: WA
# Bug: Takes stations from the sessions -> a station with no session is missing
# Bug (vi): Lấy trạm từ bảng phiên -> trạm không có phiên bị thiếu
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    counts = charging_sessions.groupby([charging_sessions["station_id"], day]).size()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([sorted(charging_sessions["station_id"].unique()), days], names=["station_id", "start_time"])
    out = counts.reindex(grid, fill_value=0).rename("sessions").reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["station_id", "date", "sessions"]]
