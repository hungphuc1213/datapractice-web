## Hướng làm

1. Viết một hàm nhỏ nhận một dòng (một Series) và trả về thông báo.
2. `flights.apply(f, axis=1)` gọi hàm đó cho từng dòng; dùng khi logic kết hợp nhiều cột và định dạng văn bản.
3. Cột delay chứa số thực (vì có NaN), nên chuyển bằng `int(...)` trước khi định dạng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    def message(row):
        if pd.isna(row["delay_min"]):
            return "Cancelled"
        if row["delay_min"] > 0:
            return f"Delayed {int(row['delay_min'])} min"
        return f"On time - {int(row['passengers'])} passengers"

    out = flights[["flight_id"]].copy()
    out["message"] = flights.apply(message, axis=1)
    return out
```

## Lỗi thường gặp

- Định dạng số thực → 'Delayed 25.0 min'
- Dùng >= 0 → chuyến đến đúng giờ hiện 'Delayed 0 min'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
