# Expected verdict: WA
# Bug: Uses cut (equal-width ranges) instead of qcut (equal-size groups)
# Bug (vi): Dùng cut (khoảng bằng nhau) thay vì qcut (nhóm bằng nhau)
import numpy as np
import pandas as pd


def solve(flights):
    op = flights[flights["passengers"] > 0].sort_values("flight_id").copy()
    lf = op["passengers"] / op["seats"]
    op["quartile"] = pd.cut(lf, 4, labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    op["load_factor"] = lf.round(3)
    return op[["flight_id", "load_factor", "quartile"]]
