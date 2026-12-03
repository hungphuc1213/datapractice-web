# Expected verdict: WA
# Bug: Merges on title_id only -> every rating gets the title's minutes from all users
# Bug (vi): Chỉ merge theo title_id -> mỗi đánh giá nhận số phút của mọi người xem nội dung đó
import numpy as np
import pandas as pd


def solve(watch_sessions, ratings):
    watched = watch_sessions.groupby("title_id", as_index=False)["minutes_watched"].sum()
    out = ratings.merge(watched, on="title_id", how="left")
    out["minutes"] = out["minutes_watched"].fillna(0).astype(int)
    return out[["user_id", "title_id", "rating", "minutes"]]
