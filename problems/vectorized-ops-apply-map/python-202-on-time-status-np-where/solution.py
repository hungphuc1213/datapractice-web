import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["status"] = np.where(flights["delay_min"].isna(), "Cancelled",
                             np.where(flights["delay_min"] <= 15, "On time", "Delayed"))
    return out
