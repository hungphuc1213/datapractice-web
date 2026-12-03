# Expected verdict: WA
# Bug: Adds P(card) and P(wallet) without subtracting the overlap
# Bug (vi): Cộng P(thẻ) và P(ví) mà không trừ phần giao
import numpy as np
import pandas as pd


def solve(payments):
    g = payments.assign(both=payments["used_card"] * payments["used_wallet"]).groupby("month")
    out = pd.DataFrame({
        "p_card": g["used_card"].mean(),
        "p_wallet": g["used_wallet"].mean(),
        "p_both": g["both"].mean(),
    })
    out["p_card_or_wallet"] = out["p_card"] + out["p_wallet"]
    return out.round(3).reset_index().sort_values("month")
