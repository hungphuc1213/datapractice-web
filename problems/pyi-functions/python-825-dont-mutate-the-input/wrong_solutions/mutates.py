# Expected verdict: WA
# Bug: adds `total` and changes `price` inside the caller's dicts
# Bug (vi): thêm `total` và sửa `price` ngay trong dict của nơi gọi
def with_fee(bookings):
    for b in bookings:
        b["price"] = b["price"] + 5000
        b["total"] = b["price"] * b["tickets"]
    return bookings
