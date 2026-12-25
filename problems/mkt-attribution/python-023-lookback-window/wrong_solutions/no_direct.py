# Expected verdict: WA
# Bug: Loses the orders without a contact
# Bug (vi): Làm mất đơn không có tiếp xúc
import numpy as np
import pandas as pd


def solve(orders, touches):
    m = orders.merge(touches, on="customer_id", how="left")
    age = m["ordered_at"] - m["touched_at"]
    res = {}
    for name, days in (("orders_7d", 7), ("orders_30d", 30)):
        last = m[age <= pd.Timedelta(days=days)].sort_values("touched_at").drop_duplicates("customer_id", keep="last")
        ch = orders["customer_id"].map(last.set_index("customer_id")["channel"])
        res[name] = ch.value_counts()
    out = pd.DataFrame(res).fillna(0).astype(int).rename_axis("channel").reset_index()
    out["change"] = out["orders_30d"] - out["orders_7d"]
    return out.sort_values("channel")
