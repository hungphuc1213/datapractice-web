## Hướng làm

1. `Series.median()` mặc định bỏ qua NaN.
2. `fillna(giá_trị)` thay giá trị thiếu bằng giá trị đó.
3. Tính cờ từ cột **gốc** bằng `isna()`; sau khi điền thì không còn giá trị nào bị thiếu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id"]].copy()
    median = bookings["technician_rating"].median()
    out["rating_filled"] = bookings["technician_rating"].fillna(median)
    out["was_missing"] = bookings["technician_rating"].isna()
    return out
```

## Lỗi thường gặp

- Điền bằng trung bình thay vì trung vị
- Điền bằng 0 → kéo mọi trung bình xuống
- Tính cờ sau khi điền → luôn False

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
