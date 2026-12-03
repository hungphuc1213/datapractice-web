# Expected verdict: WA
# Bug: Returns the lower-cased names instead of the stored names
# Bug (vi): Trả về tên đã viết thường thay vì tên gốc
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.copy()
    out["item_name"] = out["item_name"].str.lower()
    m = out["item_name"].str.contains("latte") & ~out["item_name"].str.contains("decaf")
    return out.loc[m, ["item_id", "item_name", "category", "price"]]
