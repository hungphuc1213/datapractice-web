## Hướng làm

1. Biến tên rỗng thành NaN bằng `.str.strip().replace("", np.nan)` để `dropna` nhận ra.
2. Đọc giá bằng `to_numeric(errors="coerce")` (văn bản không hợp lệ → NaN).
3. `dropna(subset=[...])` xóa các dòng thiếu bất kỳ cột nào trong danh sách. Sau đó `technician_id` không còn NaN nên `astype(int)` chạy được (nó báo lỗi khi còn NaN).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "technician_id"]].copy()
    out["name"] = bookings["customer_name"].str.strip().replace("", np.nan)
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    out = out.dropna(subset=["name", "technician_id", "price_usd"])
    out["technician_id"] = out["technician_id"].astype(int)
    return out[["booking_id", "name", "technician_id", "price_usd"]]
```

## Lỗi thường gặp

- Tên rỗng ('' sau khi strip) không được coi là thiếu
- Quên technician_id trong dropna → lượt chưa phân công vẫn còn (thợ NaN)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
