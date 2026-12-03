# Expected verdict: WA
# Bug: Uses qcut (equal-size groups) instead of fixed boundaries
# Bug (vi): Dùng qcut (nhóm bằng nhau) thay vì biên cố định
import numpy as np
import pandas as pd


def solve(routes):
    out = routes[["route_code", "distance_km"]].copy()
    out["band"] = pd.qcut(routes["distance_km"], 3, labels=["Short", "Medium", "Long"]).astype(str)
    return out
