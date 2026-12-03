# Expected verdict: WA
# Bug: Sorts by price only, ignoring the section
# Bug (vi): Chỉ sắp theo giá, bỏ qua nhóm món
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.sort_values(["price", "item_id"], ascending=[False, True])
    return out[["item_id", "category", "item_name", "price"]]
