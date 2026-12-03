## Hướng làm

1. Làm sạch khóa trước khi dùng: `o['city'].strip().upper()`.

## Lời giải mẫu

```python
def revenue_by_city(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            city = o["city"].strip().upper()
            totals[city] = totals.get(city, 0) + o["qty"] * o["price"]
    return {c: totals[c] for c in sorted(totals)}
```

## Lỗi thường gặp

- nhóm theo chuỗi thành phố gốc: 'HCM' và 'hcm ' bị tách riêng

## Tự làm lại

Đóng tab này, tự viết lại hàm `revenue_by_city` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
