import numpy as np
import pandas as pd


def solve(orders):
    o = orders.sort_values(["customer_id", "order_date", "order_id"])
    first = o.groupby("customer_id")["order_date"].nth(0)
    second = o.groupby("customer_id")["order_date"].nth(1)
    out = pd.DataFrame({"customer_id": o.loc[second.index, "customer_id"].values, "second": second.values})
    out["first"] = out["customer_id"].map(o.groupby("customer_id")["order_date"].first())
    out["days_to_second"] = (out["second"] - out["first"]).dt.days
    out["bucket"] = np.select([out["days_to_second"] <= 14, out["days_to_second"] <= 30], ["0-14", "15-30"], default="31+")
    out["first_order"] = out["first"].dt.strftime("%Y-%m-%d")
    out["second_order"] = out["second"].dt.strftime("%Y-%m-%d")
    return out.sort_values("customer_id")[["customer_id", "first_order", "second_order", "days_to_second", "bucket"]]
