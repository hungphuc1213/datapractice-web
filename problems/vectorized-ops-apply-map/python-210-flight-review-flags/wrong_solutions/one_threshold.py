# Expected verdict: WA
# Bug: Uses the 60% threshold for domestic flights too
# Bug (vi): Dùng ngưỡng 60% cho cả chuyến nội địa
import numpy as np
import pandas as pd


def solve(flights, routes):
    op = flights[flights["passengers"] > 0].copy()
    op["region"] = op["route_code"].map(routes.set_index("route_code")["region"])
    lf = op["passengers"] / op["seats"] * 100
    conditions = [op["delay_min"] > 120, (op["region"] == "International") & (lf < 60), (op["region"] == "Domestic") & (lf < 60)]
    op["flag"] = np.select(conditions, ["Long delay", "Empty international", "Empty domestic"], default="")
    op["load_factor_pct"] = lf.round(1)
    out = op[op["flag"] != ""].sort_values(["flag", "flight_id"])
    return out[["flight_id", "route_code", "region", "load_factor_pct", "delay_min", "flag"]]
