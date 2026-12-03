# Expected verdict: WA
# Bug: No fillna('other') -> unmapped statuses disappear from the counts
# Bug (vi): Không fillna('other') -> trạng thái không ánh xạ được biến mất khỏi bảng đếm
import numpy as np
import pandas as pd


def solve(bookings):
    key = bookings["status"].str.strip().str.lower()
    mapping = {"completed": "completed", "complete": "completed", "done": "completed", "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled", "pending": "pending", "new": "pending"}
    clean = key.map(mapping)
    out = clean.value_counts().rename_axis("status_clean").reset_index(name="bookings")
    return out.sort_values(["bookings", "status_clean"], ascending=[False, True])
