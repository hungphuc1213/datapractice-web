# Expected verdict: WA
# Bug: Takes only the first month as the value of the customer
# Bug (vi): Chỉ lấy tháng đầu làm giá trị của khách
import numpy as np
import pandas as pd


def solve(channel_cost, orders):
    g = orders.groupby("channel")
    out = channel_cost.copy().set_index("channel")
    n = g["customer_id"].nunique()
    out["customers"] = n
    out["cac"] = (out["acquisition_cost"] / n).round(0)
    out["ltv_12m"] = (orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum() / n).round(0)
    out["ltv_to_cac"] = (g["contribution"].sum() / out["acquisition_cost"]).round(2)
    first = orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum()
    out["paid_by_first_order"] = np.where(first.reindex(out.index) >= out["acquisition_cost"], "yes", "no")
    return out.reset_index().sort_values("channel")[["channel", "customers", "cac", "ltv_12m", "ltv_to_cac", "paid_by_first_order"]]
