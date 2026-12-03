import numpy as np
import pandas as pd


def solve(bookings):
    city = bookings["city"].str.strip().str.lower()
    mapping = {"ho chi minh city": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City", "saigon": "Ho Chi Minh City",
               "ha noi": "Hanoi", "hanoi": "Hanoi", "da nang": "Da Nang", "danang": "Da Nang", "can tho": "Can Tho"}

    out = bookings[["booking_id"]].copy()
    out["city_clean"] = city.map(mapping).fillna("Unknown")
    return out
