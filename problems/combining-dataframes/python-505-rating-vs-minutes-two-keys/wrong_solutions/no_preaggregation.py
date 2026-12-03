# Expected verdict: WA
# Bug: Merges raw sessions -> one rating row per session (duplicated ratings)
# Bug (vi): Merge phiên xem thô -> mỗi phiên một dòng đánh giá (đánh giá bị nhân bản)
import numpy as np
import pandas as pd


def solve(watch_sessions, ratings):
    out = ratings.merge(watch_sessions, on=["user_id", "title_id"], how="left")
    out["minutes"] = out["minutes_watched"].fillna(0).astype(int)
    return out[["user_id", "title_id", "rating", "minutes"]]
