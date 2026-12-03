import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    median = bookings["technician_rating"].median()
    out["rating_filled"] = bookings["technician_rating"].fillna(median)
    out["was_missing"] = bookings["technician_rating"].isna()
    return out
