## Hướng làm

1. Nối các khóa để vào đối tượng lồng: `order['customer']['address']['city']`.
2. JSON `null` trở thành `None`.

## Lời giải mẫu

```python
import json


def order_summary(json_text):
    order = json.loads(json_text)
    total = sum(i["qty"] * i["price"] for i in order["items"])
    if order["voucher"] is not None:
        total -= order["voucher"]["amount"]
    return {"order_id": order["order_id"], "city": order["customer"]["address"]["city"], "items": len(order["items"]), "total": total}
```

## Lỗi thường gặp

- quên trừ voucher
- items = tổng số lượng thay vì số dòng món

## Tự làm lại

Đóng tab này, tự viết lại hàm `order_summary` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
