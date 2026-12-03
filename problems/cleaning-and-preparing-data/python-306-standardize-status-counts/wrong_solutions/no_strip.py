# Expected verdict: WA
# Bug: Forgets strip() -> 'done ' and 'Pending ' go to other
# Bug (vi): Quên strip() -> 'done ' và 'Pending ' rơi vào other
import numpy as np
import pandas as pd


def solve(bookings):
    key = bookings["status"].str.lower()
    mapping = {"completed": "completed", "complete": "completed", "done": "completed", "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled", "pending": "pending", "new": "pending"}
    clean = key.map(mapping).fillna("other")
    out = clean.value_counts().rename_axis("status_clean").reset_index(name="bookings")
    return out.sort_values(["bookings", "status_clean"], ascending=[False, True])
