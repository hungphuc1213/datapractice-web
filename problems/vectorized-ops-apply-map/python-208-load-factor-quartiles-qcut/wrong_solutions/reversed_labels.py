# Expected verdict: WA
# Bug: Labels reversed -> the fullest flights are called Q1
# Bug (vi): Đảo nhãn -> chuyến đông nhất bị gọi là Q1
import numpy as np
import pandas as pd


def solve(flights):
    op = flights[flights["passengers"] > 0].sort_values("flight_id").copy()
    lf = op["passengers"] / op["seats"]
    op["quartile"] = pd.qcut(lf.rank(method="first"), 4, labels=["Q4", "Q3", "Q2", "Q1"]).astype(str)
    op["load_factor"] = lf.round(3)
    return op[["flight_id", "load_factor", "quartile"]]
