# Expected verdict: WA
# Bug: Forgets to exclude decaf drinks
# Bug (vi): Quên loại đồ uống decaf
import numpy as np
import pandas as pd


def solve(menu_items):
    m = menu_items["item_name"].str.lower().str.contains("latte")
    return menu_items.loc[m, ["item_id", "item_name", "category", "price"]]
