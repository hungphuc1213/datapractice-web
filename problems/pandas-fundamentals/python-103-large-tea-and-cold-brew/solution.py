import numpy as np
import pandas as pd


def solve(menu_items):
    mask = menu_items["category"].isin(["Tea", "Cold Brew"]) & (menu_items["size"] == "Large")
    return menu_items.loc[mask, ["item_id", "item_name", "category", "price"]]
