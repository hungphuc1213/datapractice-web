# Expected verdict: WA
# Bug: Left-merges raw orders -> repeat buyers count several times as signups
# Bug (vi): Left merge đơn thô -> khách mua lại bị tính nhiều lần là khách đăng ký
import numpy as np
import pandas as pd


def solve(customers, orders):
    c = customers.merge(orders, on="customer_id", how="left")
    out = c.groupby("acquisition_channel", as_index=False).agg(signups=("customer_id", "count"), buyers=("order_id", "count"), revenue=("amount_usd", "sum"))
    out["conversion_pct"] = (out["buyers"] / out["signups"] * 100).round(1)
    out["revenue_per_signup"] = (out["revenue"] / out["signups"]).round(2)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue_per_signup", ascending=False)[["acquisition_channel", "signups", "buyers", "conversion_pct", "revenue", "revenue_per_signup"]]
