import numpy as np
import pandas as pd


def solve(bookings):
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out = bookings[["booking_id", "price_text"]].copy()
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    return out
