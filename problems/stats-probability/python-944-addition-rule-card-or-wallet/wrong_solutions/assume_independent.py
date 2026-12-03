# Expected verdict: WA
# Bug: Assumes independence: P(both) = P(card) × P(wallet)
# Bug (vi): Giả định độc lập: P(cả hai) = P(thẻ) × P(ví)
import numpy as np
import pandas as pd


def solve(payments):
    g = payments.assign(both=payments["used_card"] * payments["used_wallet"]).groupby("month")
    out = pd.DataFrame({
        "p_card": g["used_card"].mean(),
        "p_wallet": g["used_wallet"].mean(),
        "p_both": g["used_card"].mean() * g["used_wallet"].mean(),
    })
    out["p_card_or_wallet"] = out["p_card"] + out["p_wallet"] - out["p_both"]
    return out.round(3).reset_index().sort_values("month")
