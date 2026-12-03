def with_fee(bookings):
    for b in bookings:
        b["price"] = b["price"] + 5000
        b["total"] = b["price"] * b["tickets"]
    return bookings
