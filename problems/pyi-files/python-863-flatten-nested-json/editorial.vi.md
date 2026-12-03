## Hướng làm

1. Duyệt list đã đọc.
2. Đọc từng trường lồng và đặt tên phẳng.
3. Xử lý voucher tùy chọn bằng biểu thức điều kiện.

## Lời giải mẫu

```python
import json


def flatten_orders(json_text):
    rows = []
    for o in json.loads(json_text):
        c = o["customer"]
        rows.append({
            "order_id": o["order_id"],
            "restaurant_id": o["restaurant_id"],
            "customer_name": c["name"],
            "customer_city": c["address"]["city"],
            "customer_district": c["address"]["district"],
            "voucher_code": o["voucher"]["code"] if o["voucher"] else None,
        })
    return rows
```

## Lỗi thường gặp

- voucher_code giữ cả đối tượng voucher

## Tự làm lại

Đóng tab này, tự viết lại hàm `flatten_orders` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
