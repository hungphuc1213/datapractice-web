# Expected verdict: WA
# Bug: No length check -> too short / too long numbers are kept
# Bug (vi): Không kiểm tra độ dài -> số quá ngắn / quá dài vẫn được giữ
import numpy as np
import pandas as pd


def solve(bookings):
    digits = bookings["phone"].str.replace(r"\D", "", regex=True)
    intl = digits.str.startswith("84") & (digits.str.len() == 11)
    digits = digits.where(~intl, "0" + digits.str[2:])
    out = bookings[["booking_id", "phone"]].copy()
    out["phone_clean"] = digits
    return out
