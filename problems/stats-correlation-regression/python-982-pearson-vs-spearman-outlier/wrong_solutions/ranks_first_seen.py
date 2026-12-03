# Expected verdict: WA
# Bug: Ranks with `method='first'` before Pearson -> tied staff counts get different ranks
# Bug (vi): Xếp hạng bằng `method='first'` trước khi tính Pearson -> các cửa hàng cùng số nhân viên nhận hạng khác nhau
import numpy as np
import pandas as pd


def solve(stores):
    rx = stores["staff"].rank(method="first")
    ry = stores["revenue"].rank(method="first")
    return pd.DataFrame(
        {"method": ["pearson", "spearman"], "r": [round(stores["staff"].corr(stores["revenue"]), 4), round(rx.corr(ry), 4)]}
    )
