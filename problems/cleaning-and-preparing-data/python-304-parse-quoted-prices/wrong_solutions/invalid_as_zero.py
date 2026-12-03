# Expected verdict: WA
# Bug: Turns invalid prices into 0 instead of NaN
# Bug (vi): Biến giá không hợp lệ thành 0 thay vì NaN
import numpy as np
import pandas as pd


def solve(bookings):
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out = bookings[["booking_id", "price_text"]].copy()
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce").fillna(0)
    return out
