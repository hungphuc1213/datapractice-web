import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "service_type"]].copy()
    out["units"] = bookings["service_type"].str.extract(r"(\d+)\s*units?", expand=False).astype(float).fillna(1).astype(int)
    out["is_urgent"] = bookings["service_type"].str.contains("urgent", case=False)
    return out
