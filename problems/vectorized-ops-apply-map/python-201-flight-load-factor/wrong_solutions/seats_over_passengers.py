# Expected verdict: WA
# Bug: Divides seats by passengers (inverted ratio)
# Bug (vi): Lấy số ghế chia hành khách (đảo ngược tỉ số)
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "route_code", "passengers", "seats"]].copy()
    out["load_factor_pct"] = (flights["seats"] / flights["passengers"].replace(0, np.nan) * 100).round(1)
    return out
