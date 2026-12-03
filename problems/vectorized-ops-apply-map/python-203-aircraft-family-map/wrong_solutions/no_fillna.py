# Expected verdict: WA
# Bug: map without fillna -> unknown codes become NaN instead of 'Other'
# Bug (vi): map không có fillna -> mã lạ thành NaN thay vì 'Other'
import numpy as np
import pandas as pd


def solve(flights):
    makers = {"A320": "Airbus", "A321": "Airbus", "B737": "Boeing", "B787": "Boeing", "ATR72": "ATR", "E190": "Embraer"}
    out = flights[["flight_id", "aircraft"]].copy()
    out["manufacturer"] = flights["aircraft"].map(makers)
    return out
