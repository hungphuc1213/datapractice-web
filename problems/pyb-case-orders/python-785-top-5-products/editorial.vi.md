## Hướng làm

1. Doanh thu theo sản phẩm trong một dict.
2. `sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:5]`.

## Lời giải mẫu

```python
def top_products(orders):
    revenue = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
    ranked = sorted(revenue.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:5]
```

## Lỗi thường gặp

- xếp theo số lượng bán
- sắp tăng dần: 5 sản phẩm yếu nhất

## Tự làm lại

Đóng tab này, tự viết lại hàm `top_products` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
