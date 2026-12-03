# Expected verdict: WA
# Bug: Ignores the +84 country code -> international formats become NaN
# Bug (vi): Bỏ qua mã +84 -> số dạng quốc tế thành NaN
import numpy as np
import pandas as pd


def solve(bookings):
    digits = bookings["phone"].str.replace(r"\D", "", regex=True)
    valid = (digits.str.len() == 10) & digits.str.startswith("0")
    out = bookings[["booking_id", "phone"]].copy()
    out["phone_clean"] = digits.where(valid)
    return out
