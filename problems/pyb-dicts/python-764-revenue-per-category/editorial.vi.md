## Hướng làm

1. `totals.get(cat, 0) + amount` cộng vào tổng hiện tại (lần đầu là 0).

## Lời giải mẫu

```python
def revenue_by_category(orders):
    totals = {}
    for o in orders:
        amount = o["qty"] * o["price"]
        totals[o["category"]] = totals.get(o["category"], 0) + amount
    return totals
```

## Lỗi thường gặp

- gán thành tiền của dòng thay vì cộng dồn
- chỉ cộng đơn giá (quên số lượng)

## Tự làm lại

Đóng tab này, tự viết lại hàm `revenue_by_category` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
