import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.sort_values(["category", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "category", "item_name", "price"]]
