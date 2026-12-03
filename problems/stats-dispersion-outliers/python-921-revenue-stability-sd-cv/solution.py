import numpy as np
import pandas as pd


def solve(daily_revenue):
    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(mean_revenue="mean", sd_revenue="std")
    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
    return g.round(2).sort_values("cv_pct")
