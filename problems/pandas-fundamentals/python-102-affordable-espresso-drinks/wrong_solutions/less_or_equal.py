# Expected verdict: WA
# Bug: Uses <= 4.50 -> items at exactly 4.50 are included
# Bug (vi): Dùng <= 4.50 -> món giá đúng 4.50 bị lấy
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = (menu_items["category"] == "Espresso") & (menu_items["price"] <= 4.50)
    return menu_items.loc[mask, ["item_id", "item_name", "size", "price"]]
