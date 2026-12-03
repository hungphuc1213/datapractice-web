# Expected verdict: WA
# Bug: Computes P(promo | buy) instead of P(buy | promo)
# Bug (vi): Tính P(khuyến mãi | mua) thay vì P(mua | khuyến mãi)
import numpy as np
import pandas as pd


def solve(visits):
    rows = []
    for ch, g in visits.groupby("channel"):
        p_buy = g["purchased"].mean()
        p_buy_promo = g.loc[g["purchased"] == 1, "saw_promo"].mean()
        lift = p_buy_promo / p_buy
        rows.append({"channel": ch, "p_buy": round(p_buy, 3), "p_buy_given_promo": round(p_buy_promo, 3),
                     "lift": round(lift, 2), "independent": "yes" if abs(lift - 1) < 0.1 else "no"})
    return pd.DataFrame(rows).sort_values("channel")
