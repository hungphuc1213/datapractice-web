import numpy as np
import pandas as pd


def solve(bookings):
    biz = ['customer_name', 'phone', 'city', 'service_type', 'technician_id', 'booked_at', 'price_text', 'technician_rating', 'status']
    kept = bookings.sort_values("booking_id").drop_duplicates(subset=biz, keep="first")
    return kept[["booking_id", "customer_name", "status"]]
