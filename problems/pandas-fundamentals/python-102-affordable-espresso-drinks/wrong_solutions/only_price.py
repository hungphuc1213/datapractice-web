# Expected verdict: WA
# Bug: Forgets the category condition
# Bug (vi): Quên điều kiện nhóm món
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.loc[menu_items["price"] < 4.50, ["item_id", "item_name", "size", "price"]]
