# Expected verdict: WA
# Bug: ranks by copies sold instead of revenue
# Bug (vi): xếp hạng theo số cuốn bán thay vì doanh thu
def bestseller_board(books):
    rows = sorted(books, key=lambda b: (-b["sold"], b["title"]))[:5]
    return [(i + 1, b["title"], b["sold"] * b["price"]) for i, b in enumerate(rows)]
