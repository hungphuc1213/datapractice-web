# Expected verdict: WA
# Bug: Case-sensitive search -> 'URGENT' is missed
# Bug (vi): Tìm phân biệt hoa thường -> sót 'URGENT'
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "service_type"]].copy()
    out["units"] = bookings["service_type"].str.extract(r"(\d+)\s*units?", expand=False).astype(float).fillna(1).astype(int)
    out["is_urgent"] = bookings["service_type"].str.contains("urgent")
    return out
