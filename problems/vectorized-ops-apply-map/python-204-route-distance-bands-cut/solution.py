import numpy as np
import pandas as pd


def solve(routes):
    out = routes[["route_code", "distance_km"]].copy()
    out["band"] = pd.cut(routes["distance_km"], bins=[0, 800, 2000, np.inf],
                         labels=["Short", "Medium", "Long"], right=False).astype(str)
    return out
