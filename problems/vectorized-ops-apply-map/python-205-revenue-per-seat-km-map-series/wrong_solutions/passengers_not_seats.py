# Expected verdict: WA
# Bug: Divides by passengers instead of seats (that is yield, not RASK)
# Bug (vi): Chia cho hành khách thay vì số ghế (đó là yield, không phải RASK)
import numpy as np
import pandas as pd


def solve(flights, routes):
    dist = routes.set_index("route_code")["distance_km"]
    out = flights[["flight_id", "route_code"]].copy()
    out["distance_km"] = flights["route_code"].map(dist)
    out["rask_cents"] = (flights["revenue_usd"] * 100 / (flights["passengers"].replace(0, np.nan) * out["distance_km"])).round(2)
    return out
