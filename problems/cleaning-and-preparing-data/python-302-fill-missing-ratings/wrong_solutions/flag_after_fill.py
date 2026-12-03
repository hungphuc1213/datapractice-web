# Expected verdict: WA
# Bug: Computes the flag after filling -> always False
# Bug (vi): Tính cờ sau khi điền -> luôn False
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    out["rating_filled"] = bookings["technician_rating"].fillna(bookings["technician_rating"].median())
    out["was_missing"] = out["rating_filled"].isna()
    return out
