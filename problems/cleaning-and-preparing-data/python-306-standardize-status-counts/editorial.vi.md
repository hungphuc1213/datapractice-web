## Hướng làm

1. Chuẩn hóa bằng `str.strip().str.lower()` để `'done '` và `'Done'` thành cùng một key.
2. `map` + `fillna("other")` chuyển mọi key thành một trong bốn nhãn.
3. `value_counts()` đếm từng nhãn; `rename_axis(...).reset_index(name=...)` biến kết quả thành hai cột có tên. Sắp xếp theo yêu cầu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    key = bookings["status"].str.strip().str.lower()
    mapping = {"completed": "completed", "complete": "completed", "done": "completed",
               "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled",
               "pending": "pending", "new": "pending"}
    clean = key.map(mapping).fillna("other")
    out = clean.value_counts().rename_axis("status_clean").reset_index(name="bookings")
    return out.sort_values(["bookings", "status_clean"], ascending=[False, True])
```

## Lỗi thường gặp

- Quên strip() → 'done ' và 'Pending ' rơi vào other
- Không fillna('other') → trạng thái không ánh xạ được biến mất khỏi bảng đếm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
