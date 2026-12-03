# Expected verdict: WA
# Bug: Columns in the wrong order
# Bug (vi): Các cột sai thứ tự
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items[["category", "item_name", "price"]].rename(columns={"item_name": "name", "category": "section", "price": "price_usd"})
