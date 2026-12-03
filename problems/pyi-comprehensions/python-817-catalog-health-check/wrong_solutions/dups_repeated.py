# Expected verdict: WA
# Bug: duplicate_names lists a name once per extra copy (no set)
# Bug (vi): duplicate_names lặp tên theo số bản trùng (không dùng set)
def catalog_health(products):
    names = [p["name"] for p in products]
    return {"missing_price": [p["sku"] for p in products if p["price"] is None],
            "duplicate_names": sorted(n for n in names if names.count(n) > 1),
            "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
            "in_stock_pct": round(100 * sum(1 for p in products if p["stock"] > 0) / len(products), 1)}
