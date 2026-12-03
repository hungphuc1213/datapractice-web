# Expected verdict: WA
# Bug: sort_values + head(3) -> tied items are cut off
# Bug (vi): sort_values + head(3) -> các món đồng hạng bị cắt mất
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.sort_values("price", ascending=False).head(3)[["item_id", "item_name", "price"]]
