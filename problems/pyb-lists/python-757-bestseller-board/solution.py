def bestseller_board(books):
    rows = [(b["title"], b["sold"] * b["price"]) for b in books]
    rows = sorted(rows, key=lambda r: (-r[1], r[0]))
    return [(i + 1, title, revenue) for i, (title, revenue) in enumerate(rows[:5])]
