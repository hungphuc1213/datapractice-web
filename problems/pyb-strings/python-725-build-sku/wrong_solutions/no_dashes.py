# Expected verdict: WA
# Bug: joins the parts without '-'
# Bug (vi): nối các phần mà không có '-'
def build_skus(products):
    return [(p["category"][:3] + p["size"] + p["color"][:3]).upper() for p in products]
