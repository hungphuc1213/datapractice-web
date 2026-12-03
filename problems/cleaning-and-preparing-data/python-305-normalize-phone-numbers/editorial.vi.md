## Hướng làm

1. `str.replace(r"\D", "", regex=True)` xóa mọi ký tự không phải chữ số (`\D` = không phải chữ số).
2. Nhận diện `84` + 11 chữ số và dựng lại số đó bằng `"0" + digits.str[2:]`; `Series.where(điều_kiện, khác)` giữ giá trị ở chỗ điều kiện True và lấy `khác` ở chỗ còn lại.
3. Cuối cùng `digits.where(valid)` đặt NaN cho các số không phải 10 chữ số bắt đầu bằng 0.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    digits = bookings["phone"].str.replace(r"\D", "", regex=True)
    intl = digits.str.startswith("84") & (digits.str.len() == 11)
    digits = digits.where(~intl, "0" + digits.str[2:])
    valid = (digits.str.len() == 10) & digits.str.startswith("0")
    out = bookings[["booking_id", "phone"]].copy()
    out["phone_clean"] = digits.where(valid)
    return out
```

## Lỗi thường gặp

- Bỏ qua mã +84 → số dạng quốc tế thành NaN
- Không kiểm tra độ dài → số quá ngắn / quá dài vẫn được giữ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
