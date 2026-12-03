# Expected verdict: WA
# Bug: Computes the average on all statuses before filtering
# Bug (vi): Tính trung bình trên mọi trạng thái trước khi lọc
import numpy as np
import pandas as pd


def solve(orders):
    avg = orders.groupby("category")["gross_amount"].transform("mean")
    d = orders.assign(category_avg=avg.round(2))
    d = d[(d["status"] == "delivered") & (d["gross_amount"] > avg)]
    return d.sort_values(["category", "gross_amount", "order_id"], ascending=[True, False, True])[["order_id", "category", "gross_amount", "category_avg"]]
