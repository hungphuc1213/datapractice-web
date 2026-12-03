# Expected verdict: WA
# Bug: Uses < 15 -> a 15-minute delay is labelled Delayed
# Bug (vi): Dùng < 15 -> trễ đúng 15 phút bị gắn Delayed
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["status"] = np.where(flights["delay_min"].isna(), "Cancelled", np.where(flights["delay_min"] < 15, "On time", "Delayed"))
    return out
