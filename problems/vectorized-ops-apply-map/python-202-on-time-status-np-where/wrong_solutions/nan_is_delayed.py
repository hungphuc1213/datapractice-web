# Expected verdict: WA
# Bug: No NaN check -> cancelled flights are labelled Delayed
# Bug (vi): Không kiểm tra NaN -> chuyến bị hủy bị gắn nhãn Delayed
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["status"] = np.where(flights["delay_min"] <= 15, "On time", "Delayed")
    return out
