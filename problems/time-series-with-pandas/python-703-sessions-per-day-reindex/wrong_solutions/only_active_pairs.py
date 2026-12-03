# Expected verdict: WA
# Bug: No reindex -> zero days are missing from the grid
# Bug (vi): Không reindex -> các ngày bằng 0 bị thiếu trong lưới
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    out = charging_sessions.groupby([charging_sessions["station_id"], day]).size().rename("sessions").reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["station_id", "date", "sessions"]].sort_values(["station_id", "date"])
