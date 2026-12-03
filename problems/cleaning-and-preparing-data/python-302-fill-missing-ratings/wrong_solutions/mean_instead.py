# Expected verdict: WA
# Bug: Fills with the mean instead of the median
# Bug (vi): Điền bằng trung bình thay vì trung vị
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    out["rating_filled"] = bookings["technician_rating"].fillna(bookings["technician_rating"].mean())
    out["was_missing"] = bookings["technician_rating"].isna()
    return out
