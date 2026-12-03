# Expected verdict: WA
# Bug: Forgets to remove '$' -> every dollar price becomes NaN
# Bug (vi): Quên xóa '$' -> mọi giá có ký hiệu đô la thành NaN
import numpy as np
import pandas as pd


def solve(bookings):
    cleaned = bookings["price_text"].str.replace(",", "", regex=False)
    out = bookings[["booking_id", "price_text"]].copy()
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    return out
