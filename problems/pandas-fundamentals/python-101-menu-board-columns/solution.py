import numpy as np
import pandas as pd


def solve(menu_items):
    result = menu_items[["item_name", "category", "price"]]
    return result.rename(columns={"item_name": "name", "category": "section", "price": "price_usd"})
