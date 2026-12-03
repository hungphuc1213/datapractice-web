import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.loc[menu_items["calories"].isna(), ["item_id", "item_name", "category"]]
