import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    out = watch_sessions.merge(titles, on="title_id", how="inner")
    return out[["session_id", "user_id", "title_name", "genre", "minutes_watched"]]
