# Expected verdict: WA
# Bug: calories >= 400 -> items at exactly 400 are flagged
# Bug (vi): calories >= 400 -> món đúng 400 bị đánh dấu
import numpy as np
import pandas as pd


def solve(menu_items):
    df = menu_items[menu_items["is_seasonal"] == False].copy()
    df["reason"] = None
    df.loc[df["calories"] >= 400, "reason"] = "High calories"
    df.loc[df["calories"].isna() & (df["category"] == "Bakery"), "reason"] = "Unknown calories"
    out = df[df["reason"].notna()].sort_values(["reason", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "item_name", "category", "calories", "reason"]]
