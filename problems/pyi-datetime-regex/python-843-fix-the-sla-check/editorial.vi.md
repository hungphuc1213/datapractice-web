## Hướng làm

1. So sánh chuỗi đi từng ký tự: ngày đứng trước nên sai khi khác tháng.
2. Chuyển bằng `strptime` rồi so sánh datetime.

## Lời giải mẫu

```python
from datetime import datetime


def late_shipments(shipments):
    fmt = "%d/%m/%Y"
    return [s["parcel"] for s in shipments
            if datetime.strptime(s["delivered"], fmt) > datetime.strptime(s["promised"], fmt)]
```

## Lỗi thường gặp

- so sánh chuỗi 'DD/MM/YYYY': '03/03/2026' < '28/02/2026' theo thứ tự chữ

## Tự làm lại

Đóng tab này, tự viết lại hàm `late_shipments` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
