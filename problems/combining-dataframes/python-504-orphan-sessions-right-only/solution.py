import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    m = titles[["title_id"]].merge(watch_sessions, on="title_id", how="right", indicator=True)
    return m.loc[m["_merge"] == "right_only", ["session_id", "title_id", "minutes_watched"]]
