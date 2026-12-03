# Expected verdict: WA
# Bug: Counts orders instead of distinct customers
# Bug (vi): Đếm đơn thay vì số khách khác nhau
import numpy as np
import pandas as pd


def solve(orders, customers):
    d = orders[["customer_id", "order_date"]].copy()
    d["order_month"] = d["order_date"].dt.to_period("M")
    d["cohort"] = d.groupby("customer_id")["order_month"].transform("min")
    d["month_index"] = (d["order_month"] - d["cohort"]).apply(lambda p: p.n)
    active = d.groupby(["cohort", "month_index"])["customer_id"].count().unstack(fill_value=0)
    ret = active.div(active[0], axis=0).mul(100).round(1)
    ret.columns = [f"m{c}" for c in ret.columns]
    ret.index = ret.index.astype(str)
    return ret.rename_axis("cohort").reset_index()
