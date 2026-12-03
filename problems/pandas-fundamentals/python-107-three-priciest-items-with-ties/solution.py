import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.nlargest(3, "price", keep="all")[["item_id", "item_name", "price"]]
