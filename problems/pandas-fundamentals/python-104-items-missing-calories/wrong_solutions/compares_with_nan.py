# Expected verdict: WA
# Bug: Compares with == np.nan -> always False, no rows
# Bug (vi): So sánh == np.nan -> luôn False, không có dòng nào
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.loc[menu_items["calories"] == np.nan, ["item_id", "item_name", "category"]]
