# Expected verdict: WA
# Bug: Divides by orders instead of customers: CAC and LTV both become too small
# Bug (vi): Chia cho số đơn thay vì số khách: CAC và LTV đều quá nhỏ
import numpy as np
import pandas as pd


def solve(channel_cost, orders):
    g = orders.groupby("channel")
    out = channel_cost.copy().set_index("channel")
    n = g.size()
    out["customers"] = n
    out["cac"] = (out["acquisition_cost"] / n).round(0)
    out["ltv_12m"] = (g["contribution"].sum() / n).round(0)
    out["ltv_to_cac"] = (g["contribution"].sum() / out["acquisition_cost"]).round(2)
    first = orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum()
    out["paid_by_first_order"] = np.where(first.reindex(out.index) >= out["acquisition_cost"], "yes", "no")
    return out.reset_index().sort_values("channel")[["channel", "customers", "cac", "ltv_12m", "ltv_to_cac", "paid_by_first_order"]]
