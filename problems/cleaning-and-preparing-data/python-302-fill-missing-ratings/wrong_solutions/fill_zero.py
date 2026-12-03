# Expected verdict: WA
# Bug: Fills with 0 -> drags every average down
# Bug (vi): Điền bằng 0 -> kéo mọi trung bình xuống
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    out["rating_filled"] = bookings["technician_rating"].fillna(0)
    out["was_missing"] = bookings["technician_rating"].isna()
    return out
