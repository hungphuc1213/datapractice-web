def brand_report(products):
    good = [p for p in products if p["rating"] >= 4.0]
    brands = sorted({p["brand"] for p in good})
    return {b: round(sum(p["price"] for p in good if p["brand"] == b) / sum(1 for p in good if p["brand"] == b))
            for b in brands}
