import numpy as np
import pandas as pd


def solve(flights, routes):
    dist = routes.set_index("route_code")["distance_km"]
    out = flights[["flight_id", "route_code"]].copy()
    out["distance_km"] = flights["route_code"].map(dist)
    out["rask_cents"] = (flights["revenue_usd"] * 100 / (flights["seats"] * out["distance_km"])).round(2)
    return out
