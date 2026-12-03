import numpy as np
import pandas as pd


def solve(orders, customers):
    d = orders[["customer_id", "order_date"]].copy()
    d["order_month"] = d["order_date"].dt.to_period("M")
    d["cohort"] = d.groupby("customer_id")["order_month"].transform("min")
    d["month_index"] = (d["order_month"] - d["cohort"]).apply(lambda p: p.n)
    active = d.groupby(["cohort", "month_index"])["customer_id"].nunique().unstack(fill_value=0)
    active = active.reindex(columns=range(active.columns.max() + 1), fill_value=0)  # no gap in m0..mN
    ret = active.div(active[0], axis=0).mul(100).round(1)
    ret.columns = [f"m{c}" for c in ret.columns]
    ret.index = ret.index.astype(str)
    return ret.rename_axis("cohort").reset_index()
