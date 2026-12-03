## Hướng làm

1. Giữ hai dict: số đơn theo khách, và chi tiêu theo khách theo nhóm (dict lồng trong dict).
2. Với mỗi khách, tìm nhóm có chi tiêu lớn nhất.
3. Tạo dict kết quả theo thứ tự mã khách.

## Lời giải mẫu

```python
def customer_profiles(orders):
    spend = {}
    counts = {}
    for o in orders:
        c = o["customer"]
        counts[c] = counts.get(c, 0) + 1
        cats = spend.setdefault(c, {})
        cats[o["category"]] = cats.get(o["category"], 0) + o["amount"]
    result = {}
    for c in sorted(spend):
        cats = spend[c]
        top = None
        for cat, value in cats.items():
            if top is None or value > cats[top]:
                top = cat
        result[c] = {"orders": counts[c], "total": sum(cats.values()), "top_category": top}
    return result
```

## Lỗi thường gặp

- top_category = nhóm mua nhiều lần nhất, không phải chi nhiều tiền nhất
- top_category = nhóm của đơn lớn nhất

## Tự làm lại

Đóng tab này, tự viết lại hàm `customer_profiles` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
