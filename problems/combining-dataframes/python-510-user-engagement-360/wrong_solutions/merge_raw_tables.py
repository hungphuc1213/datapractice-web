# Expected verdict: WA
# Bug: Merges the raw sessions and ratings before aggregating -> many-to-many rows inflate every count
# Bug (vi): Merge phiên và đánh giá thô trước khi tổng hợp -> các dòng nhiều-nhiều làm phình mọi con số
import numpy as np
import pandas as pd


def solve(users, watch_sessions, ratings):
    m = users[["user_id", "plan"]].merge(watch_sessions, on="user_id", how="left").merge(ratings[["user_id", "rating"]], on="user_id", how="left")
    out = m.groupby(["user_id", "plan"], as_index=False).agg(sessions=("session_id", "count"), minutes=("minutes_watched", "sum"), ratings_given=("rating", "count"), avg_rating=("rating", "mean"))
    out["minutes"] = out["minutes"].astype(int)
    out["avg_rating"] = out["avg_rating"].round(2)
    out["segment"] = np.select([out["sessions"] == 0, out["ratings_given"] >= 3, out["minutes"] >= 300], ["Inactive", "Critic", "Binger"], default="Casual")
    return out.sort_values("user_id")[["user_id", "plan", "sessions", "minutes", "ratings_given", "avg_rating", "segment"]]
