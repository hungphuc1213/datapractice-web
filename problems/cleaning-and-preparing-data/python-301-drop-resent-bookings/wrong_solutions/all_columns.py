# Expected verdict: WA
# Bug: drop_duplicates() on every column -> booking_id differs, nothing is dropped
# Bug (vi): drop_duplicates() trên mọi cột -> booking_id khác nhau nên không dòng nào bị bỏ
import numpy as np
import pandas as pd


def solve(bookings):
    kept = bookings.drop_duplicates()
    return kept[["booking_id", "customer_name", "status"]]
