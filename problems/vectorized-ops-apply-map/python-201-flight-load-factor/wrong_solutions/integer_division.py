# Expected verdict: WA
# Bug: Uses // -> the percentage is truncated to a whole number
# Bug (vi): Dùng // -> phần trăm bị cắt thành số nguyên
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "route_code", "passengers", "seats"]].copy()
    out["load_factor_pct"] = flights["passengers"] * 100 // flights["seats"]
    return out
