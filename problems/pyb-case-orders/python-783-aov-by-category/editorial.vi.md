## Hướng làm

1. Hai dict: tổng giá trị và số đơn theo nhóm.
2. Chia ở cuối, rồi sắp theo giá trị.

## Lời giải mẫu

```python
def aov_by_category(orders):
    value, count = {}, {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            c = o["category"]
            value[c] = value.get(c, 0) + o["qty"] * o["price"]
            count[c] = count.get(c, 0) + 1
    aov = {c: round(value[c] / count[c]) for c in value}
    return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
```

## Lỗi thường gặp

- lấy trung bình đơn giá, bỏ qua số lượng
- tính cả đơn hủy và trả hàng

## Tự làm lại

Đóng tab này, tự viết lại hàm `aov_by_category` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
