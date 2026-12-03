## Hướng làm

1. Vòng lặp lồng (hoặc comprehension lồng): đơn, rồi đến món.

## Lời giải mẫu

```python
import json


def line_items(json_text):
    return [(o["order_id"], i["dish"], i["qty"], i["qty"] * i["price"]) for o in json.loads(json_text) for i in o["items"]]
```

## Lỗi thường gặp

- amount = đơn giá
- chỉ giữ món đầu tiên của mỗi đơn

## Tự làm lại

Đóng tab này, tự viết lại hàm `line_items` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
