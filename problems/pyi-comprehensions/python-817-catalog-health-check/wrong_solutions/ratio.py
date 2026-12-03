# Expected verdict: WA
# Bug: in_stock_pct as a ratio (0.62) instead of a percent
# Bug (vi): in_stock_pct là tỷ lệ (0.62) thay vì phần trăm
def catalog_health(products):
    names = [p["name"] for p in products]
    return {"missing_price": [p["sku"] for p in products if p["price"] is None],
            "duplicate_names": sorted({n for n in names if names.count(n) > 1}),
            "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
            "in_stock_pct": round(sum(1 for p in products if p["stock"] > 0) / len(products), 1)}
