## Hướng làm

1. Duyệt các đơn.
2. Làm sạch trạng thái bằng `.strip().lower()` trước khi so sánh.
3. Cộng qty × price.

## Lời giải mẫu

```python
def completed_revenue(orders):
    total = 0
    for o in orders:
        if o["status"].strip().lower() == "completed":
            total += o["qty"] * o["price"]
    return total
```

## Lỗi thường gặp

- so sánh status == 'completed' mà không làm sạch: bỏ sót 'Completed '
- tính cả đơn đã hủy và trả hàng

## Tự làm lại

Đóng tab này, tự viết lại hàm `completed_revenue` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
