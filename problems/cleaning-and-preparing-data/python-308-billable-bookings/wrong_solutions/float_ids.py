# Expected verdict: WA
# Bug: Forgets technician_id in dropna -> unassigned bookings stay (NaN technician)
# Bug (vi): Quên technician_id trong dropna -> lượt chưa phân công vẫn còn (thợ NaN)
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "technician_id"]].copy()
    out["name"] = bookings["customer_name"].str.strip().replace("", np.nan)
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    out = out.dropna(subset=["name", "price_usd"])
    return out[["booking_id", "name", "technician_id", "price_usd"]]
