# Expected verdict: WA
# Bug: Inner merge -> returns users who DID watch
# Bug (vi): Inner merge -> trả về người ĐÃ xem
import numpy as np
import pandas as pd


def solve(users, watch_sessions):
    m = users.merge(watch_sessions[["user_id"]], on="user_id", how="inner")
    return m[["user_id", "country", "plan"]].drop_duplicates()
