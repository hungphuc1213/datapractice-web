# Expected verdict: WA
# Bug: Counts all statuses towards the 5 -> sellers with many cancellations qualify
# Bug (vi): Đếm mọi trạng thái vào ngưỡng 5 -> người bán hủy nhiều cũng đạt
import numpy as np
import pandas as pd


def solve(orders):
    kept = orders.groupby("seller_id").filter(lambda g: len(g) >= 5)
    kept = kept[kept["status"] == "delivered"]
    return kept[["order_id", "seller_id", "gross_amount"]]
