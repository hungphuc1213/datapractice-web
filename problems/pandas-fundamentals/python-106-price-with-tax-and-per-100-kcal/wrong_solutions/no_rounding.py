# Expected verdict: WA
# Bug: Forgets to round to 2 decimals
# Bug (vi): Quên làm tròn 2 chữ số thập phân
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items[["item_id", "item_name", "price"]].copy()
    out["price_with_tax"] = menu_items["price"] * 1.08
    kcal = menu_items["calories"].where(menu_items["calories"] > 0)
    out["price_per_100kcal"] = menu_items["price"] / kcal * 100
    return out
