import numpy as np
import pandas as pd


def solve(menu_items):
    name = menu_items["item_name"].str.lower()
    m = name.str.contains("latte") & ~name.str.contains("decaf")
    return menu_items.loc[m, ["item_id", "item_name", "category", "price"]]
