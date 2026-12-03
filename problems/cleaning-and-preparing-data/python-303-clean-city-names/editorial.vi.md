## Hướng làm

1. Chuẩn hóa trước khi ánh xạ: `str.strip()` bỏ khoảng trắng hai đầu, `str.lower()` bỏ khác biệt hoa thường. Giá trị rỗng thành `''`.
2. `map(dict)` chuyển mọi biến thể đã biết; khóa lạ (kể cả `''` và NaN) thành NaN.
3. Kết thúc bằng `fillna("Unknown")`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    city = bookings["city"].str.strip().str.lower()
    mapping = {"ho chi minh city": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City", "saigon": "Ho Chi Minh City",
               "ha noi": "Hanoi", "hanoi": "Hanoi", "da nang": "Da Nang", "danang": "Da Nang", "can tho": "Can Tho"}

    out = bookings[["booking_id"]].copy()
    out["city_clean"] = city.map(mapping).fillna("Unknown")
    return out
```

## Lỗi thường gặp

- Quên strip() → ' Saigon ' và 'Hanoi ' thành Unknown
- Chỉ strip và viết hoa chữ đầu → 'Hcmc' và 'Saigon' vẫn là thành phố riêng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
