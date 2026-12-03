## Hướng làm

1. `date.fromisoformat(d).isocalendar()` cho (năm ISO, tuần, thứ).
2. Định dạng tuần bằng `:02d`.

## Lời giải mẫu

```python
from datetime import date


def period_keys(dates):
    out = []
    for d in dates:
        day = date.fromisoformat(d)
        year, week, _ = day.isocalendar()
        out.append((f"{year}-W{week:02d}", d[:7]))
    return out
```

## Lỗi thường gặp

- dùng %U (tuần bắt đầu Chủ nhật, có tuần 0) thay vì tuần ISO
- tuần không có số 0 đứng đầu ('2026-W3')

## Tự làm lại

Đóng tab này, tự viết lại hàm `period_keys` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
