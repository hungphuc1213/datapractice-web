# Expected verdict: WA
# Bug: Keeps cancelled flights -> they fill Q1 and shift every boundary
# Bug (vi): Giữ chuyến bị hủy -> chúng chiếm Q1 và làm lệch mọi biên
import numpy as np
import pandas as pd


def solve(flights):
    op = flights.sort_values("flight_id").copy()
    lf = op["passengers"] / op["seats"]
    op["quartile"] = pd.qcut(lf.rank(method="first"), 4, labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    op["load_factor"] = lf.round(3)
    return op[["flight_id", "load_factor", "quartile"]]
