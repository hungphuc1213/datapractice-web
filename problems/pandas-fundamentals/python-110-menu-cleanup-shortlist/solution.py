import numpy as np
import pandas as pd


def solve(menu_items):
    regular = menu_items[menu_items["is_seasonal"] == False].copy()
    regular["reason"] = None
    regular.loc[regular["calories"] > 400, "reason"] = "High calories"
    unknown = regular["calories"].isna() & (regular["category"] == "Bakery")
    regular.loc[unknown, "reason"] = "Unknown calories"
    out = regular[regular["reason"].notna()]
    out = out.sort_values(["reason", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "item_name", "category", "calories", "reason"]]
