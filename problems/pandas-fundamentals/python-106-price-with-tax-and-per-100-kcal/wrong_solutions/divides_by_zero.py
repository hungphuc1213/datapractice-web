# Expected verdict: WA
# Bug: Divides by 0 calories -> inf instead of NaN
# Bug (vi): Chia cho 0 calo -> ra inf thay vì NaN
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items[["item_id", "item_name", "price"]].copy()
    out["price_with_tax"] = (menu_items["price"] * 1.08).round(2)
    out["price_per_100kcal"] = (menu_items["price"] / menu_items["calories"] * 100).round(2)
    return out
