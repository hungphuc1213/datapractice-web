# Expected verdict: WA
# Bug: Uses the signup month as cohort instead of the first-order month
# Bug (vi): Dùng tháng đăng ký làm cohort thay vì tháng đơn đầu tiên
import numpy as np
import pandas as pd


def solve(orders, customers):
    d = orders[["customer_id", "order_date"]].merge(customers[["customer_id", "signup_date"]], on="customer_id")
    d["order_month"] = d["order_date"].dt.to_period("M")
    d["cohort"] = d["signup_date"].dt.to_period("M")
    d["month_index"] = (d["order_month"] - d["cohort"]).apply(lambda p: p.n)
    active = d.groupby(["cohort", "month_index"])["customer_id"].nunique().unstack(fill_value=0)
    ret = active.div(active[0], axis=0).mul(100).round(1)
    ret.columns = [f"m{c}" for c in ret.columns]
    ret.index = ret.index.astype(str)
    return ret.rename_axis("cohort").reset_index()
