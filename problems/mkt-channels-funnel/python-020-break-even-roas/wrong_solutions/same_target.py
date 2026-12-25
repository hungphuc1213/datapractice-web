# Expected verdict: WA
# Bug: Uses a ROAS of 3 for every product, whatever its margin
# Bug (vi): Dùng mốc ROAS bằng 3 cho mọi sản phẩm, bất kể biên lãi
import numpy as np
import pandas as pd


def solve(campaigns):
    d = campaigns.copy()
    d["roas"] = (d["revenue"] / d["spend"]).round(2)
    d["break_even_roas"] = (100 / d["margin_pct"]).round(2)
    d["profit"] = (d["revenue"] * d["margin_pct"] / 100 - d["spend"]).round(0)
    d["decision"] = np.where(d["roas"] >= 3, "Scale", "Fix or stop")
    return d.sort_values("profit", ascending=False)[["campaign", "roas", "break_even_roas", "profit", "decision"]]
