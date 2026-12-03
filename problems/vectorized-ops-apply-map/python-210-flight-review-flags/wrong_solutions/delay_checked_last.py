# Expected verdict: WA
# Bug: Checks the load rules before the delay rule -> a long-delayed empty flight gets the wrong flag
# Bug (vi): Kiểm tra quy tắc lấp đầy trước quy tắc trễ -> chuyến vắng và trễ lâu bị gắn sai cờ
import numpy as np
import pandas as pd


def solve(flights, routes):
    op = flights[flights["passengers"] > 0].copy()
    op["region"] = op["route_code"].map(routes.set_index("route_code")["region"])
    lf = op["passengers"] / op["seats"] * 100
    conditions = [(op["region"] == "International") & (lf < 60), (op["region"] == "Domestic") & (lf < 50), op["delay_min"] > 120]
    op["flag"] = np.select(conditions, ["Empty international", "Empty domestic", "Long delay"], default="")
    op["load_factor_pct"] = lf.round(1)
    out = op[op["flag"] != ""].sort_values(["flag", "flight_id"])
    return out[["flight_id", "route_code", "region", "load_factor_pct", "delay_min", "flag"]]
