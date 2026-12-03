def with_fee(bookings):
    return [{**b, "total": (b["price"] + 5000) * b["tickets"]} for b in bookings]
