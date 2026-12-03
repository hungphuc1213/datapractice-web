# Expected verdict: WA
# Bug: counts only the lower-case spelling (FreeShip, FREESHIP are missed)
# Bug (vi): chỉ đếm cách viết thường (bỏ sót FreeShip, FREESHIP)
def count_keyword(reviews, keyword):
    return sum(r.count(keyword) for r in reviews)
