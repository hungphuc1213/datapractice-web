# Expected verdict: WA
# Bug: Uses | instead of & -> cheap items of every category slip in
# Bug (vi): Dùng | thay cho & -> món rẻ của mọi nhóm lọt vào
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = (menu_items["category"] == "Espresso") | (menu_items["price"] < 4.50)
    return menu_items.loc[mask, ["item_id", "item_name", "size", "price"]]
