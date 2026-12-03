# Expected verdict: WA
# Bug: Divides each group's purchases by all sessions -> a joint probability, not a conditional one
# Bug (vi): Chia số lần mua của mỗi nhóm cho tổng số phiên -> ra xác suất đồng thời chứ không phải có điều kiện
import numpy as np
import pandas as pd


def solve(sessions):
    df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
    g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
    g["p_purchase_given_group"] = (g["purchases"] / len(sessions)).round(4)
    g["share_of_purchases"] = (g["purchases"] / g["purchases"].sum()).round(4)
    return g.sort_values("group")
