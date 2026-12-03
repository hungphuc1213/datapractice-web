import numpy as np
import pandas as pd


def solve(flights):
    def message(row):
        if pd.isna(row["delay_min"]):
            return "Cancelled"
        if row["delay_min"] > 0:
            return f"Delayed {int(row['delay_min'])} min"
        return f"On time - {int(row['passengers'])} passengers"

    out = flights[["flight_id"]].copy()
    out["message"] = flights.apply(message, axis=1)
    return out
