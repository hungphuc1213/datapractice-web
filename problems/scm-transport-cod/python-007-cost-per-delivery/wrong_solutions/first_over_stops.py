# Expected verdict: WA
# Bug: Divides first-attempt successes by all attempts
# Bug (vi): Chia số đơn giao được lần đầu cho mọi lần giao
import numpy as np
import pandas as pd


def solve(routes, stops):
    s = stops.merge(routes[["route_id", "hub"]], on="route_id")
    cost = routes.groupby("hub")["route_cost"].sum()
    g = s.groupby("hub")
    orders = g["order_id"].nunique()
    done = s[s["outcome"] == "delivered"].groupby("hub")["order_id"].nunique()
    first = s[(s["attempt_no"] == 1) & (s["outcome"] == "delivered")].groupby("hub")["order_id"].nunique()
    out = pd.DataFrame({
        "orders": orders, "delivered_orders": done,
        "first_attempt_pct": (first / g.size() * 100).round(2),
        "cost_per_delivery": (cost / done).round(0),
    }).reset_index()
    return out.sort_values(["cost_per_delivery", "hub"], ascending=[False, True])
