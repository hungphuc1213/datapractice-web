## Hướng làm

1. `str.extract(r"(\d+)\s*units?")` trả về các chữ số được bắt trong ngoặc, NaN khi không có mẫu (`s?` cho phép số nhiều không bắt buộc).
2. Chuyển sang số, điền 1 cho giá trị thiếu và ép sang `int`.
3. `str.contains("urgent", case=False)` bỏ qua chữ hoa thường.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "service_type"]].copy()
    out["units"] = bookings["service_type"].str.extract(r"(\d+)\s*units?", expand=False).astype(float).fillna(1).astype(int)
    out["is_urgent"] = bookings["service_type"].str.contains("urgent", case=False)
    return out
```

## Lỗi thường gặp

- Thiếu số thiết bị thành 0 thay vì 1
- Tìm phân biệt hoa thường → sót 'URGENT'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
