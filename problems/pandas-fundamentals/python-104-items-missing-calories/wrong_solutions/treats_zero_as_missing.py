# Expected verdict: WA
# Bug: Treats 0 calories as missing
# Bug (vi): Coi 0 calo là thiếu
import numpy as np
import pandas as pd


def solve(menu_items):
    m = menu_items["calories"].isna() | (menu_items["calories"] == 0)
    return menu_items.loc[m, ["item_id", "item_name", "category"]]
