# Expected verdict: WA
# Bug: Counts every contact, so an order is counted several times
# Bug (vi): Đếm mọi lần tiếp xúc nên một đơn bị tính nhiều lần
import numpy as np
import pandas as pd


def solve(orders, touches):
    m = orders.merge(touches, on="customer_id", how="left")
    age = m["ordered_at"] - m["touched_at"]
    res = {}
    for name, days in (("orders_7d", 7), ("orders_30d", 30)):
        last = m[age <= pd.Timedelta(days=days)]
        ch = pd.concat([last["channel"], pd.Series(["Direct"] * int((~orders["customer_id"].isin(last["customer_id"])).sum()), dtype=object)])
        res[name] = ch.value_counts()
    out = pd.DataFrame(res).fillna(0).astype(int).rename_axis("channel").reset_index()
    out["change"] = out["orders_30d"] - out["orders_7d"]
    return out.sort_values("channel")
