# Expected verdict: WA
# Bug: averages every product, not only those rated 4.0+
# Bug (vi): lấy trung bình mọi sản phẩm, không chỉ sản phẩm từ 4.0
def brand_report(products):
    brands = sorted({p["brand"] for p in products if p["rating"] >= 4.0})
    return {b: round(sum(p["price"] for p in products if p["brand"] == b) / sum(1 for p in products if p["brand"] == b))
            for b in brands}
