import numpy as np
import pandas as pd


def solve(watch_sessions):
    mobile = watch_sessions[watch_sessions["device"] == "Mobile"].assign(source="mobile_team")
    tv = watch_sessions[watch_sessions["device"] == "TV"].assign(source="tv_team")
    out = pd.concat([mobile, tv], ignore_index=True)
    return out[["session_id", "device", "minutes_watched", "source"]]
