# Expected verdict: WA
# Bug: reverse=True on (rating, price): ties put the expensive product first
# Bug (vi): reverse=True trên (rating, price): khi bằng điểm sản phẩm đắt đứng trước
def ranked_names(products):
    return [p["name"] for p in sorted(products, key=lambda p: (p["rating"], p["price"]), reverse=True)]
