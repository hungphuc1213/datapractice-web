# Expected verdict: WA
# Bug: removes items while looping over the same list: books right after a removed one are skipped
# Bug (vi): xóa phần tử khi đang duyệt chính list đó: cuốn đứng ngay sau cuốn bị xóa bị bỏ qua
def in_stock_titles(books):
    books = list(books)
    for b in books:
        if b["stock"] == 0:
            books.remove(b)
    return [b["title"] for b in books]
