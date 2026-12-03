# Expected verdict: WA
# Bug: Blank names ('' after strip) are not treated as missing
# Bug (vi): Tên rỗng ('' sau khi strip) không được coi là thiếu
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "technician_id"]].copy()
    out["name"] = bookings["customer_name"].str.strip()
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    out = out.dropna(subset=["name", "technician_id", "price_usd"])
    out["technician_id"] = out["technician_id"].astype(int)
    return out[["booking_id", "name", "technician_id", "price_usd"]]
