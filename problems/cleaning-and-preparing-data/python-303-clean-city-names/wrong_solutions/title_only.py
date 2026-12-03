# Expected verdict: WA
# Bug: Only strips and title-cases -> 'Hcmc' and 'Saigon' stay separate cities
# Bug (vi): Chỉ strip và viết hoa chữ đầu -> 'Hcmc' và 'Saigon' vẫn là thành phố riêng
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    out["city_clean"] = bookings["city"].str.strip().str.title().replace("", np.nan).fillna("Unknown")
    return out
