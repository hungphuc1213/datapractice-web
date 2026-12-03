# Expected verdict: WA
# Bug: sorts by revenue only: tied books keep the input order
# Bug (vi): chỉ sắp theo doanh thu: sách bằng doanh thu giữ thứ tự đầu vào
def bestseller_board(books):
    rows = sorted(((b["title"], b["sold"] * b["price"]) for b in books), key=lambda r: r[1], reverse=True)
    return [(i + 1, t, r) for i, (t, r) in enumerate(rows[:5])]
