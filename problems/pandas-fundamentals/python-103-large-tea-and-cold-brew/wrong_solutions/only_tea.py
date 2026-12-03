# Expected verdict: WA
# Bug: Keeps only Tea, forgets Cold Brew
# Bug (vi): Chỉ giữ Tea, quên Cold Brew
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = (menu_items["category"] == "Tea") & (menu_items["size"] == "Large")
    return menu_items.loc[mask, ["item_id", "item_name", "category", "price"]]
