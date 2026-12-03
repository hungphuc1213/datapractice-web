# Expected verdict: WA
# Bug: Uses `pd.cut` with the default `right=True` -> a price of exactly 100, 200… lands in the band below
# Bug (vi): Dùng `pd.cut` với mặc định `right=True` -> giá đúng bằng 100, 200… rơi vào khoảng bên dưới
import numpy as np
import pandas as pd


LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


def solve(products):
    band = pd.cut(products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], labels=LABELS)
    counts = band.value_counts().reindex(LABELS, fill_value=0)
    out = pd.DataFrame({"price_band": LABELS, "products": counts.to_numpy()})
    out["share_pct"] = (out["products"] / len(products) * 100).round(2)
    return out
