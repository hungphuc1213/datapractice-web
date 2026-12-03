## Hướng làm

1. `str.replace("$", "", regex=False)` xóa đúng ký tự đó (với `regex=True`, `$` mang nghĩa cuối chuỗi).
2. `pd.to_numeric(series, errors="coerce")` chuyển được gì thì chuyển và đặt NaN ở chỗ văn bản không phải số, thay vì báo lỗi.
3. Giữ văn bản gốc cạnh số đã đọc để có thể kiểm tra kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out = bookings[["booking_id", "price_text"]].copy()
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    return out
```

## Lỗi thường gặp

- Thay ',' bằng '.' → '1,200' thành 1.2
- Quên xóa '$' → mọi giá có ký hiệu đô la thành NaN
- Biến giá không hợp lệ thành 0 thay vì NaN

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
