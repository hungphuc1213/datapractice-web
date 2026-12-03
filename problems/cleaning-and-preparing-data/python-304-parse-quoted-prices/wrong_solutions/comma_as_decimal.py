# Expected verdict: WA
# Bug: Replaces ',' with '.' -> '1,200' becomes 1.2
# Bug (vi): Thay ',' bằng '.' -> '1,200' thành 1.2
import numpy as np
import pandas as pd


def solve(bookings):
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", ".", regex=False)
    out = bookings[["booking_id", "price_text"]].copy()
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    return out
