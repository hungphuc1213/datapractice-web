def in_stock_titles(books):
    result = []
    for b in books:
        if b["stock"] > 0:
            result.append(b["title"])
    return result
