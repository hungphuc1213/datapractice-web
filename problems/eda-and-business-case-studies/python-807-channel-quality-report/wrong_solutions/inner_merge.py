# Expected verdict: WA
# Bug: Inner merge -> customers without orders vanish, conversion is always 100%
# Bug (vi): Inner merge -> khách không có đơn biến mất, chuyển đổi luôn 100%
import numpy as np
import pandas as pd


def solve(customers, orders):
    c = customers.merge(orders, on="customer_id")
    out = c.groupby("acquisition_channel", as_index=False).agg(signups=("customer_id", "nunique"), buyers=("customer_id", "nunique"), revenue=("amount_usd", "sum"))
    out["conversion_pct"] = (out["buyers"] / out["signups"] * 100).round(1)
    out["revenue_per_signup"] = (out["revenue"] / out["signups"]).round(2)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue_per_signup", ascending=False)[["acquisition_channel", "signups", "buyers", "conversion_pct", "revenue", "revenue_per_signup"]]
