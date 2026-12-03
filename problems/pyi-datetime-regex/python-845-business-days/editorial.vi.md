## Hướng làm

1. `weekday()` là 0 cho thứ Hai ... 6 cho Chủ nhật.
2. Đưa ngày lễ vào set các ngày để tra cứu nhanh.
3. Lặp khi `day <= last`.

## Lời giải mẫu

```python
from datetime import date, timedelta


def business_days(start, end, holidays):
    day = date.fromisoformat(start)
    last = date.fromisoformat(end)
    off = {date.fromisoformat(h) for h in holidays}
    count = 0
    while day <= last:
        if day.weekday() < 5 and day not in off:
            count += 1
        day += timedelta(days=1)
    return count
```

## Lỗi thường gặp

- dừng trước ngày cuối (day < last)
- bỏ qua ngày lễ

## Tự làm lại

Đóng tab này, tự viết lại hàm `business_days` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
