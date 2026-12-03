## Hướng làm

1. Viết quy tắc thành `paid and (in_stock or backorder_ok)`.
2. Tính cho từng đơn.

## Lời giải mẫu

```python
def approve(orders):
    return [o["paid"] and (o["in_stock"] or o["backorder_ok"]) for o in orders]
```

## Lỗi thường gặp

- thiếu ngoặc: đơn chưa thanh toán nhưng chấp nhận chờ hàng vẫn được duyệt
- đòi cả ba điều kiện cùng đúng

## Tự làm lại

Đóng tab này, tự viết lại hàm `approve` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
