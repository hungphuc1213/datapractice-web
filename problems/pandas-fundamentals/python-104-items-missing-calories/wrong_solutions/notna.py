# Expected verdict: WA
# Bug: Uses notna() -> returns the measured items instead
# Bug (vi): Dùng notna() -> trả về các món đã đo
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.loc[menu_items["calories"].notna(), ["item_id", "item_name", "category"]]
