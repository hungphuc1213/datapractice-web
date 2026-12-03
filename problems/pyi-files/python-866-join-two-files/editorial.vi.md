## Hướng làm

1. Nạp JSON thành dict theo mã nhà hàng.
2. Với mỗi dòng CSV, `.get(id, {})` rồi `.get('name')` trả về None khi không có.

## Lời giải mẫu

```python
import csv
import io
import json


def join_files(orders_csv, restaurants_json):
    restaurants = json.loads(restaurants_json)
    rows = []
    for r in csv.DictReader(io.StringIO(orders_csv)):
        info = restaurants.get(r["restaurant"], {})
        rows.append({"order_id": r["order_id"], "restaurant_name": info.get("name"), "city": info.get("city"),
                     "amount": int(r["qty"]) * int(r["price"])})
    return rows
```

## Lỗi thường gặp

- bỏ các đơn có nhà hàng không tìm thấy (inner join)

## Tự làm lại

Đóng tab này, tự viết lại hàm `join_files` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
