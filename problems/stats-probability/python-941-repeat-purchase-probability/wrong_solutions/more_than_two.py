# Expected verdict: WA
# Bug: Counts customers with more than 2 orders (> 2) instead of 2 or more
# Bug (vi): Đếm khách có nhiều hơn 2 đơn (> 2) thay vì từ 2 đơn trở lên
import numpy as np
import pandas as pd


def solve(orders):
    per_customer = orders.groupby("customer_id")["order_id"].count()
    repeat = int((per_customer > 2).sum())
    return pd.DataFrame(
        {
            "customers": [len(per_customer)],
            "repeat_customers": [repeat],
            "repeat_rate": [round(repeat / len(per_customer), 4)],
        }
    )
