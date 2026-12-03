# Expected verdict: WA
# Bug: Filters delivered orders first -> cancel rate is always 0 and order counts shrink
# Bug (vi): Lọc đơn đã giao trước -> tỉ lệ hủy luôn bằng 0 và số đơn bị thu hẹp
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders[orders["status"] == "delivered"].copy()
    d["tier"] = d["seller_id"].map(sellers.set_index("seller_id")["tier"])
    d["is_cancelled"] = d["status"] == "cancelled"
    d["delivered_net"] = d["gross_amount"] - d["discount"].fillna(0)
    out = d.groupby("tier", as_index=False).agg(sellers=("seller_id", "nunique"), orders=("order_id", "count"), cancel_rate_pct=("is_cancelled", "mean"), delivered_net=("delivered_net", "sum"))
    out["net_per_seller"] = (out["delivered_net"] / out["sellers"]).round(2)
    out["cancel_rate_pct"] = (out["cancel_rate_pct"] * 100).round(1)
    out["delivered_net"] = out["delivered_net"].round(2)
    return out.sort_values("net_per_seller", ascending=False)
