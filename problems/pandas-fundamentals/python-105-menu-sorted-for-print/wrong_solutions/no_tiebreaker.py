# Expected verdict: WA
# Bug: Breaks price ties by item_id descending
# Bug (vi): Phân định giá bằng nhau theo item_id giảm dần
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.sort_values(["category", "price"], ascending=[True, False], kind="mergesort")
    return out.iloc[::-1].iloc[::-1][["item_id", "category", "item_name", "price"]].sort_values(["category", "price", "item_id"], ascending=[True, False, False])
