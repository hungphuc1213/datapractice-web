# Expected verdict: WA
# Bug: Formats the float delay -> 'Delayed 25.0 min'
# Bug (vi): Định dạng số thực -> 'Delayed 25.0 min'
import numpy as np
import pandas as pd


def solve(flights):
    def message(row):
        if pd.isna(row["delay_min"]):
            return "Cancelled"
        if row["delay_min"] > 0:
            return f"Delayed {row['delay_min']} min"
        return f"On time - {int(row['passengers'])} passengers"

    out = flights[["flight_id"]].copy()
    out["message"] = flights.apply(message, axis=1)
    return out
