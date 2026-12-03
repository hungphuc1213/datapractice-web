# Expected verdict: WA
# Bug: Counts every seller of the tier, including those without orders
# Bug (vi): Đếm mọi người bán của hạng, kể cả người không có đơn
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders.copy()
    d["tier"] = d["seller_id"].map(sellers.set_index("seller_id")["tier"])
    d["is_cancelled"] = d["status"] == "cancelled"
    d["delivered_net"] = np.where(d["status"] == "delivered", d["gross_amount"] - d["discount"].fillna(0), 0.0)
    out = d.groupby("tier", as_index=False).agg(orders=("order_id", "count"), cancel_rate_pct=("is_cancelled", "mean"), delivered_net=("delivered_net", "sum"))
    out["sellers"] = out["tier"].map(sellers["tier"].value_counts())
    out["net_per_seller"] = (out["delivered_net"] / out["sellers"]).round(2)
    out["cancel_rate_pct"] = (out["cancel_rate_pct"] * 100).round(1)
    out["delivered_net"] = out["delivered_net"].round(2)
    return out[["tier", "sellers", "orders", "cancel_rate_pct", "delivered_net", "net_per_seller"]].sort_values("net_per_seller", ascending=False)
