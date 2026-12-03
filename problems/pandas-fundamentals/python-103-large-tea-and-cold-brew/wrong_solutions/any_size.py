# Expected verdict: WA
# Bug: Forgets the size filter
# Bug (vi): Quên lọc cỡ
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = menu_items["category"].isin(["Tea", "Cold Brew"])
    return menu_items.loc[mask, ["item_id", "item_name", "category", "price"]]
