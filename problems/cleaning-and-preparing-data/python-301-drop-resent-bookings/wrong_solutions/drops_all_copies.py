# Expected verdict: WA
# Bug: keep=False -> drops the original too
# Bug (vi): keep=False -> bỏ luôn cả bản gốc
import numpy as np
import pandas as pd


def solve(bookings):
    biz = ['customer_name', 'phone', 'city', 'service_type', 'technician_id', 'booked_at', 'price_text', 'technician_rating', 'status']
    kept = bookings.drop_duplicates(subset=biz, keep=False)
    return kept[["booking_id", "customer_name", "status"]]
