## Hướng làm

1. Một vòng lặp: làm sạch trạng thái, đếm đơn trả hàng, bỏ qua đơn chưa hoàn thành.
2. Cộng dồn doanh thu, số đơn và hai tổng theo thành phố / sản phẩm.
3. Hàm phụ `best_key(totals)` chọn tên đứng đầu theo quy tắc khi bằng nhau.

## Lời giải mẫu

```python
def best_key(totals):
    return sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]


def dashboard(orders):
    revenue, count, returned = 0, 0, 0
    by_city, by_product = {}, {}
    for o in orders:
        status = o["status"].strip().lower()
        if status == "returned":
            returned += 1
        if status != "completed":
            continue
        amount = o["qty"] * o["price"]
        revenue += amount
        count += 1
        city = o["city"].strip().upper()
        by_city[city] = by_city.get(city, 0) + amount
        by_product[o["product"]] = by_product.get(o["product"], 0) + amount
    return {
        "revenue": revenue,
        "orders": count,
        "aov": round(revenue / count),
        "top_city": best_key(by_city),
        "top_product": best_key(by_product),
        "return_rate": round(returned / len(orders), 3),
    }
```

## Lỗi thường gặp

- return_rate chia cho số đơn hoàn thành thay vì tổng số đơn
- top_city mà không làm sạch tên thành phố

## Tự làm lại

Đóng tab này, tự viết lại hàm `dashboard` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
