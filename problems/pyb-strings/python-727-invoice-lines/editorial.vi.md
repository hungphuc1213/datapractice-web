## Hướng làm

1. Duyệt các sản phẩm, tính thành tiền và cộng dồn tổng.
2. Tạo từng dòng bằng f-string (`.title()`, `{x:,}`).
3. Sau vòng lặp, thêm dòng TOTAL.

## Lời giải mẫu

```python
def invoice_lines(items):
    lines = []
    total = 0
    for it in items:
        amount = it["qty"] * it["price"]
        total += amount
        lines.append(f"{it['name'].title()} x{it['qty']}: {amount:,} đ")
    lines.append(f"TOTAL: {total:,} đ")
    return lines
```

## Lỗi thường gặp

- hiện đơn giá thay vì qty × price
- quên dòng TOTAL

## Tự làm lại

Đóng tab này, tự viết lại hàm `invoice_lines` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
