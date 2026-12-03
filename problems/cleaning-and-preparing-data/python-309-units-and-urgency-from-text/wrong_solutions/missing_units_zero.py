# Expected verdict: WA
# Bug: Missing units become 0 instead of 1
# Bug (vi): Thiếu số thiết bị thành 0 thay vì 1
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "service_type"]].copy()
    out["units"] = bookings["service_type"].str.extract(r"(\d+)\s*units?", expand=False).astype(float).fillna(0).astype(int)
    out["is_urgent"] = bookings["service_type"].str.contains("urgent", case=False)
    return out
