import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), spend=("amount_usd", "sum"), sub=("is_subscription", "any"))
    c["segment"] = np.where(c["sub"], "Subscriber", "One-off")
    out = c.groupby("segment", as_index=False).agg(customers=("orders", "size"), avg_orders=("orders", "mean"),
                                                    avg_spend=("spend", "mean"), median_spend=("spend", "median"))
    out[["avg_orders", "avg_spend", "median_spend"]] = out[["avg_orders", "avg_spend", "median_spend"]].round(2)
    return out.sort_values("segment")
