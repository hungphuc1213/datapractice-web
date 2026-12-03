# Expected verdict: WA
# Bug: sorts by rating only
# Bug (vi): chỉ sắp theo điểm
def ranked_names(products):
    return [p["name"] for p in sorted(products, key=lambda p: -p["rating"])]
