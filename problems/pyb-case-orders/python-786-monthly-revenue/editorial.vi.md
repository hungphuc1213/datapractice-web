## Hướng làm

1. Cắt chuỗi ngày bằng `[:7]`.
2. Cộng dồn theo khóa như mọi dict, rồi sắp các khóa (chuỗi ISO sắp đúng theo ngày).

## Lời giải mẫu

```python
def monthly_revenue(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            month = o["order_date"][:7]
            totals[month] = totals.get(month, 0) + o["qty"] * o["price"]
    return {m: totals[m] for m in sorted(totals)}
```

## Lỗi thường gặp

- dùng o['order_date'][5:7] ('03'): mất phần năm
- giữ tháng theo thứ tự xuất hiện đầu tiên

## Tự làm lại

Đóng tab này, tự viết lại hàm `monthly_revenue` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
