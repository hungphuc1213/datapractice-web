## Hướng làm

1. Bỏ qua đơn chưa hoàn thành trước (`continue`).
2. Chỉ đặt phép chuyển kiểu trong `try`; trong `except` đếm dòng lỗi và `continue`.

## Lời giải mẫu

```python
def safe_revenue(orders):
    total, bad = 0, 0
    for o in orders:
        if not o["status"].strip().lower() == "completed":
            continue
        try:
            price = int(o["price"])
        except (ValueError, TypeError):
            bad += 1
            continue
        total += o["qty"] * price
    return (total, bad)
```

## Lỗi thường gặp

- đếm cả giá lỗi trong đơn hủy / trả hàng
- dùng giá 0 cho dòng lỗi nhưng không đếm chúng

## Tự làm lại

Đóng tab này, tự viết lại hàm `safe_revenue` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
