# Expected verdict: WA
# Bug: nlargest without keep='all' -> only 3 rows even when there are ties
# Bug (vi): nlargest không có keep='all' -> chỉ 3 dòng kể cả khi đồng hạng
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.nlargest(3, "price")[["item_id", "item_name", "price"]]
