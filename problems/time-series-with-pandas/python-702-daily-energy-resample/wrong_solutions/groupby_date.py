# Expected verdict: WA
# Bug: groupby on the date -> days without sessions are missing
# Bug (vi): groupby theo ngày -> thiếu các ngày không có phiên
import numpy as np
import pandas as pd


def solve(charging_sessions):
    out = charging_sessions.groupby(charging_sessions["start_time"].dt.strftime("%Y-%m-%d"))["energy_kwh"].sum().round(2).rename_axis("date").reset_index()
    return out
