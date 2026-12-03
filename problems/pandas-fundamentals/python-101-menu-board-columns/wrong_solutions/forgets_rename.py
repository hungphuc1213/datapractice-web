# Expected verdict: WA
# Bug: Selects the right columns but forgets to rename them
# Bug (vi): Chọn đúng cột nhưng quên đổi tên
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items[["item_name", "category", "price"]]
