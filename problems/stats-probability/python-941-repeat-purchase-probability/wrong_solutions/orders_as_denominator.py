# Expected verdict: WA
# Bug: Divides by the number of orders instead of the number of customers
# Bug (vi): Chia cho số đơn thay vì số khách hàng
import numpy as np
import pandas as pd


def solve(orders):
    per_customer = orders.groupby("customer_id")["order_id"].count()
    repeat = int((per_customer >= 2).sum())
    return pd.DataFrame(
        {
            "customers": [len(per_customer)],
            "repeat_customers": [repeat],
            "repeat_rate": [round(repeat / len(orders), 4)],
        }
    )
