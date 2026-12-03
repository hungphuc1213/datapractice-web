## Hướng làm

1. Mỗi khóa một comprehension.
2. Set comprehension loại các tên trùng lặp lại.
3. `sum(1 for ... if ...)` để đếm.

## Lời giải mẫu

```python
def catalog_health(products):
    names = [p["name"] for p in products]
    return {
        "missing_price": [p["sku"] for p in products if p["price"] is None],
        "duplicate_names": sorted({n for n in names if names.count(n) > 1}),
        "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
        "in_stock_pct": round(100 * sum(1 for p in products if p["stock"] > 0) / len(products), 1),
    }
```

## Lỗi thường gặp

- duplicate_names lặp tên theo số bản trùng (không dùng set)
- in_stock_pct là tỷ lệ (0.62) thay vì phần trăm

## Tự làm lại

Đóng tab này, tự viết lại hàm `catalog_health` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
