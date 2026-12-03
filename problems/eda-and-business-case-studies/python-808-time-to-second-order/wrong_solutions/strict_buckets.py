# Expected verdict: WA
# Bug: Uses < instead of <= for the bucket edges
# Bug (vi): Dùng < thay vì <= cho biên nhóm
import numpy as np
import pandas as pd


def solve(orders):
    o = orders.sort_values(["customer_id", "order_date", "order_id"])
    o["n"] = o.groupby("customer_id").cumcount()
    f = o[o["n"] == 0].set_index("customer_id")["order_date"]
    s = o[o["n"] == 1].set_index("customer_id")["order_date"]
    out = pd.DataFrame({"first": f.reindex(s.index), "second": s}).reset_index()
    out["days_to_second"] = (out["second"] - out["first"]).dt.days
    out["bucket"] = np.select([out["days_to_second"] < 14, out["days_to_second"] < 30], ["0-14", "15-30"], default="31+")
    out["first_order"] = out["first"].dt.strftime("%Y-%m-%d")
    out["second_order"] = out["second"].dt.strftime("%Y-%m-%d")
    return out.sort_values("customer_id")[["customer_id", "first_order", "second_order", "days_to_second", "bucket"]]
