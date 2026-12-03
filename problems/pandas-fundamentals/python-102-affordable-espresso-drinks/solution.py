import numpy as np
import pandas as pd


def solve(menu_items):
    mask = (menu_items["category"] == "Espresso") & (menu_items["price"] < 4.50)
    return menu_items.loc[mask, ["item_id", "item_name", "size", "price"]]
