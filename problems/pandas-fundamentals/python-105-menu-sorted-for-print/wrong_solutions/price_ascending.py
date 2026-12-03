# Expected verdict: WA
# Bug: Sorts price ascending (cheapest first)
# Bug (vi): Sắp giá tăng dần (rẻ nhất trước)
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.sort_values(["category", "price", "item_id"])
    return out[["item_id", "category", "item_name", "price"]]
