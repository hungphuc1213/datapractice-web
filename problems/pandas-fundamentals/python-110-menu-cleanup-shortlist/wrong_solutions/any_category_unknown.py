# Expected verdict: WA
# Bug: Flags unknown calories in every category, not only Bakery
# Bug (vi): Đánh dấu thiếu calo ở mọi nhóm, không chỉ Bakery
import numpy as np
import pandas as pd


def solve(menu_items):
    df = menu_items[menu_items["is_seasonal"] == False].copy()
    df["reason"] = None
    df.loc[df["calories"] > 400, "reason"] = "High calories"
    df.loc[df["calories"].isna(), "reason"] = "Unknown calories"
    out = df[df["reason"].notna()].sort_values(["reason", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "item_name", "category", "calories", "reason"]]
