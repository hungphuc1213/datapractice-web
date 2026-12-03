import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "route_code", "passengers", "seats"]].copy()
    out["load_factor_pct"] = (flights["passengers"] / flights["seats"] * 100).round(1)
    return out
