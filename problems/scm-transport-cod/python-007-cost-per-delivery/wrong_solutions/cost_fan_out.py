# Expected verdict: WA
# Bug: Sums the route cost after the merge: a route with 10 stops is paid 10 times
# Bug (vi): Cộng chi phí sau khi merge: tuyến có 10 điểm dừng bị trả tiền 10 lần
import numpy as np
import pandas as pd


def solve(routes, stops):
    s = stops.merge(routes[["route_id", "hub"]], on="route_id")
    cost = stops.merge(routes, on="route_id").groupby("hub")["route_cost"].sum()
    g = s.groupby("hub")
    orders = g["order_id"].nunique()
    done = s[s["outcome"] == "delivered"].groupby("hub")["order_id"].nunique()
    first = s[(s["attempt_no"] == 1) & (s["outcome"] == "delivered")].groupby("hub")["order_id"].nunique()
    out = pd.DataFrame({
        "orders": orders, "delivered_orders": done,
        "first_attempt_pct": (first / orders * 100).round(2),
        "cost_per_delivery": (cost / done).round(0),
    }).reset_index()
    return out.sort_values(["cost_per_delivery", "hub"], ascending=[False, True])
