# Expected verdict: WA
# Bug: uses > 4.0 instead of >= 4.0
# Bug (vi): dùng > 4.0 thay vì >= 4.0
def brand_report(products):
    good = [p for p in products if p["rating"] > 4.0]
    return {b: round(sum(p["price"] for p in good if p["brand"] == b) / sum(1 for p in good if p["brand"] == b))
            for b in sorted({p["brand"] for p in good})}
