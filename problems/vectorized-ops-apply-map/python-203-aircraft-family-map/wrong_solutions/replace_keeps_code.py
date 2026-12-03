# Expected verdict: WA
# Bug: Uses replace -> unknown codes keep their own code instead of 'Other'
# Bug (vi): Dùng replace -> mã lạ giữ nguyên mã thay vì 'Other'
import numpy as np
import pandas as pd


def solve(flights):
    makers = {"A320": "Airbus", "A321": "Airbus", "B737": "Boeing", "B787": "Boeing", "ATR72": "ATR", "E190": "Embraer"}
    out = flights[["flight_id", "aircraft"]].copy()
    out["manufacturer"] = flights["aircraft"].replace(makers)
    return out
