# Expected verdict: WA
# Bug: Uses nsmallest -> the cheapest items
# Bug (vi): Dùng nsmallest -> lấy các món rẻ nhất
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.nsmallest(3, "price", keep="all")[["item_id", "item_name", "price"]]
