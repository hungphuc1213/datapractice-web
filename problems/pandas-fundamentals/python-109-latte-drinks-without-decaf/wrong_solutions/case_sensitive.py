# Expected verdict: WA
# Bug: Case-sensitive contains -> 'LATTE' and 'latte' are missed
# Bug (vi): contains phân biệt hoa thường -> sót 'LATTE' và 'latte'
import numpy as np
import pandas as pd


def solve(menu_items):
    m = menu_items["item_name"].str.contains("Latte") & ~menu_items["item_name"].str.contains("Decaf")
    return menu_items.loc[m, ["item_id", "item_name", "category", "price"]]
