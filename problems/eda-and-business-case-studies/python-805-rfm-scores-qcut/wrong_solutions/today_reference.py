# Expected verdict: WA
# Bug: Reference = latest order date instead of the day after -> recency off by one
# Bug (vi): Ngày tham chiếu = ngày đơn mới nhất thay vì ngày sau đó -> recency lệch một
import numpy as np
import pandas as pd


def solve(orders):
    ref = orders["order_date"].max()
    c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("order_id", "count"), monetary=("amount_usd", "sum")).sort_index()
    c["recency_days"] = (ref - c["last"]).dt.days
    score = lambda x: pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]).astype(int)
    c["r_score"] = score(-c["recency_days"])
    c["f_score"] = score(c["frequency"])
    c["m_score"] = score(c["monetary"])
    c["monetary"] = c["monetary"].round(2)
    c["rfm"] = c["r_score"].astype(str) + c["f_score"].astype(str) + c["m_score"].astype(str)
    return c.reset_index()[["customer_id", "recency_days", "frequency", "monetary", "r_score", "f_score", "m_score", "rfm"]]
