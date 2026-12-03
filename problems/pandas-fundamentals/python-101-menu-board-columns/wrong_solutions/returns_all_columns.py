# Expected verdict: WA
# Bug: Returns every column instead of the three requested
# Bug (vi): Trả về mọi cột thay vì ba cột được yêu cầu
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.rename(columns={"item_name": "name", "category": "section", "price": "price_usd"})
