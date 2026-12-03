# Expected verdict: WA
# Bug: Uses the joint P(promo and buy) instead of the conditional
# Bug (vi): Dùng xác suất đồng thời P(khuyến mãi và mua) thay vì xác suất có điều kiện
import numpy as np
import pandas as pd


def solve(visits):
    rows = []
    for ch, g in visits.groupby("channel"):
        p_buy = g["purchased"].mean()
        p_buy_promo = (g["saw_promo"] * g["purchased"]).mean()
        lift = p_buy_promo / p_buy
        rows.append({"channel": ch, "p_buy": round(p_buy, 3), "p_buy_given_promo": round(p_buy_promo, 3),
                     "lift": round(lift, 2), "independent": "yes" if abs(lift - 1) < 0.1 else "no"})
    return pd.DataFrame(rows).sort_values("channel")
