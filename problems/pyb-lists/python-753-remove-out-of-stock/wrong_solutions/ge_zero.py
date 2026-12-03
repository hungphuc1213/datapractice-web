# Expected verdict: WA
# Bug: keeps stock >= 0, i.e. every book
# Bug (vi): giữ stock >= 0, tức là mọi cuốn
def in_stock_titles(books):
    return [b["title"] for b in books if b["stock"] >= 0]
