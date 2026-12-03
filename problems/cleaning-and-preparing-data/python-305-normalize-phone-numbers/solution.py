import numpy as np
import pandas as pd


def solve(bookings):
    digits = bookings["phone"].str.replace(r"\D", "", regex=True)
    intl = digits.str.startswith("84") & (digits.str.len() == 11)
    digits = digits.where(~intl, "0" + digits.str[2:])
    valid = (digits.str.len() == 10) & digits.str.startswith("0")
    out = bookings[["booking_id", "phone"]].copy()
    out["phone_clean"] = digits.where(valid)
    return out
