# Expected verdict: WA
# Bug: Uses the last order instead of the second
# Bug (vi): Dùng đơn cuối thay vì đơn thứ hai
import numpy as np
import pandas as pd


def solve(orders):
    o = orders.sort_values(["customer_id", "order_date", "order_id"])
    g = o.groupby("customer_id")["order_date"]
    out = pd.DataFrame({"first": g.first(), "second": g.last(), "n": g.size()}).reset_index()
    out = out[out["n"] >= 2]
    out["days_to_second"] = (out["second"] - out["first"]).dt.days
    out["bucket"] = np.select([out["days_to_second"] <= 14, out["days_to_second"] <= 30], ["0-14", "15-30"], default="31+")
    out["first_order"] = out["first"].dt.strftime("%Y-%m-%d")
    out["second_order"] = out["second"].dt.strftime("%Y-%m-%d")
    return out.sort_values("customer_id")[["customer_id", "first_order", "second_order", "days_to_second", "bucket"]]
