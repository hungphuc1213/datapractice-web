## Hướng làm

1. Viết một hàm đếm nhân sự tại một ngày.
2. `pd.offsets.MonthEnd(1)` tìm ngày cuối tháng.
3. Kiểm tra: closing = opening của tháng sau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    rows = []
    for start in pd.date_range("2026-01-01", "2026-06-01", freq="MS"):
        end = start + pd.offsets.MonthEnd(1)
        before = start - pd.Timedelta(days=1)
        def present(d):
            return int(((e["hire_date"] <= d) & (e["leave_date"].isna() | (e["leave_date"] > d))).sum())
        joined = int(((e["hire_date"] >= start) & (e["hire_date"] <= end)).sum())
        rows.append((start.strftime("%Y-%m"), present(before), joined, present(before) + joined - present(end), present(end)))
    return pd.DataFrame(rows, columns=["month", "opening", "joined", "left", "closing"])
```

## Lỗi thường gặp

- Vẫn đếm người vào ngày đầu tiên đã nghỉ
- Chỉ xét những người hiện còn làm việc

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
