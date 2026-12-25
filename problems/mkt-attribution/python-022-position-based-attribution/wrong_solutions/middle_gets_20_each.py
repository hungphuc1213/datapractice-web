# Expected verdict: WA
# Bug: Gives 20% to every middle contact: long journeys exceed 100%
# Bug (vi): Cho mỗi lần ở giữa 20%: hành trình dài vượt 100%
import numpy as np
import pandas as pd


def solve(orders, touches):
    t = touches.sort_values(["order_id", "touched_at"]).merge(orders, on="order_id")
    g = t.groupby("order_id")["channel"]
    n, k = g.transform("size"), g.cumcount()
    w = np.where(n == 1, 1.0, np.where(n == 2, 0.5, np.where((k == 0) | (k == n - 1), 0.4, 0.2)))
    t["revenue"] = t["amount"] * w
    out = t.groupby("channel", as_index=False).agg(touches=("revenue", "size"), revenue=("revenue", "sum"))
    out["share_pct"] = (out["revenue"] / out["revenue"].sum() * 100).round(2)
    out["revenue"] = out["revenue"].round(0)
    return out.sort_values("channel")
