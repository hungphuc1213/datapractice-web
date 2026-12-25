# Expected verdict: WA
# Bug: Gives 40% + 40% to journeys with two contacts: 20% of the sale is lost
# Bug (vi): Cho hành trình hai lần tiếp xúc 40% + 40%: mất 20% giá trị đơn
import numpy as np
import pandas as pd


def solve(orders, touches):
    t = touches.sort_values(["order_id", "touched_at"]).merge(orders, on="order_id")
    g = t.groupby("order_id")["channel"]
    n, k = g.transform("size"), g.cumcount()
    w = np.where(n == 1, 1.0, np.where(n == 2, 0.4, np.where((k == 0) | (k == n - 1), 0.4, 0.2 / (n - 2).clip(lower=1))))
    t["revenue"] = t["amount"] * w
    out = t.groupby("channel", as_index=False).agg(touches=("revenue", "size"), revenue=("revenue", "sum"))
    out["share_pct"] = (out["revenue"] / out["revenue"].sum() * 100).round(2)
    out["revenue"] = out["revenue"].round(0)
    return out.sort_values("channel")
