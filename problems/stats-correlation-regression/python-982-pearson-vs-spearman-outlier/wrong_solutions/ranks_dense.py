# Expected verdict: WA
# Bug: Ranks with `method='dense'` -> ties are not given their average rank
# Bug (vi): Xếp hạng bằng `method='dense'` -> giá trị bằng nhau không nhận hạng trung bình
import numpy as np
import pandas as pd


def solve(stores):
    rx = stores["staff"].rank(method="dense")
    ry = stores["revenue"].rank(method="dense")
    return pd.DataFrame(
        {"method": ["pearson", "spearman"], "r": [round(stores["staff"].corr(stores["revenue"]), 4), round(rx.corr(ry), 4)]}
    )
