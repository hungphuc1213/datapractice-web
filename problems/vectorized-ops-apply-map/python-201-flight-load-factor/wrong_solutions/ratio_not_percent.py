# Expected verdict: WA
# Bug: Forgets * 100 -> a ratio instead of a percentage
# Bug (vi): Quên * 100 -> ra tỉ số thay vì phần trăm
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "route_code", "passengers", "seats"]].copy()
    out["load_factor_pct"] = (flights["passengers"] / flights["seats"]).round(1)
    return out
