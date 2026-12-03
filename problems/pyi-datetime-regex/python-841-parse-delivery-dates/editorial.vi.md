## Hướng làm

1. `strptime(chuỗi, '%d/%m/%Y')` đọc chuỗi; `%d` ngày, `%m` tháng, `%Y` năm 4 chữ số.
2. `strftime('%Y-%m-%d')` ghi lại.

## Lời giải mẫu

```python
from datetime import datetime


def to_iso(dates):
    return [datetime.strptime(d, "%d/%m/%Y").strftime("%Y-%m-%d") for d in dates]
```

## Lỗi thường gặp

- đọc bằng %m/%d/%Y: đảo ngày và tháng

## Tự làm lại

Đóng tab này, tự viết lại hàm `to_iso` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
