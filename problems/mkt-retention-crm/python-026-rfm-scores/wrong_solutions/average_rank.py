# Expected verdict: WA
# Bug: Uses average ranks: many customers with equal frequency get the same score and groups become uneven
# Bug (vi): Dùng hạng trung bình: nhiều khách bằng nhau nhận cùng điểm, các nhóm không đều
import numpy as np
import pandas as pd


def solve(orders):
    end = pd.Timestamp("2026-06-30")
    c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("amount", "size"), monetary=("amount", "sum")).reset_index()
    c["recency_days"] = (end - c["last"]).dt.days
    def score(s):
        return np.ceil(s.rank(method="average") / len(s) * 5).astype(int)
    c = c.sort_values("customer_id")
    c["r"] = 6 - score(c["recency_days"])
    c["f"] = score(c["frequency"])
    c["m"] = score(c["monetary"])
    c["rfm"] = c["r"].astype(str) + c["f"].astype(str) + c["m"].astype(str)
    return c[["customer_id", "recency_days", "frequency", "monetary", "rfm"]]
