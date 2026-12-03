import numpy as np
import pandas as pd


def solve(orders):
    per_customer = orders.groupby("customer_id")["order_id"].count()
    customers = len(per_customer)
    repeat = int((per_customer >= 2).sum())
    return pd.DataFrame(
        {"customers": [customers], "repeat_customers": [repeat], "repeat_rate": [round(repeat / customers, 4)]}
    )
