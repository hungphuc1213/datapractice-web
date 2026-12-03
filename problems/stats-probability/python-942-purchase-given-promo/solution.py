import numpy as np
import pandas as pd


def solve(sessions):
    df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
    g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
    g["p_purchase_given_group"] = (g["purchases"] / g["sessions"]).round(4)
    g["share_of_purchases"] = (g["purchases"] / g["purchases"].sum()).round(4)
    return g.sort_values("group")
