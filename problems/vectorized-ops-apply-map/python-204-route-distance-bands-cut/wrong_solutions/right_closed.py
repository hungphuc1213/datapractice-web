# Expected verdict: WA
# Bug: Default right=True -> exactly 800 km lands in Short
# Bug (vi): Mặc định right=True -> đúng 800 km rơi vào Short
import numpy as np
import pandas as pd


def solve(routes):
    out = routes[["route_code", "distance_km"]].copy()
    out["band"] = pd.cut(routes["distance_km"], bins=[0, 800, 2000, np.inf], labels=["Short", "Medium", "Long"]).astype(str)
    return out
