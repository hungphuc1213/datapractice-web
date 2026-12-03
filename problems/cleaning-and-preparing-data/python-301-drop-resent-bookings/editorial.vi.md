## Hướng làm

1. Liệt kê các cột nghiệp vụ (mọi cột trừ `booking_id`) và truyền vào `subset=`.
2. `drop_duplicates(keep="first")` giữ dòng đầu tiên của mỗi nhóm theo thứ tự hiện tại, nên hãy sắp theo `booking_id` trước.
3. Chọn ba cột kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    biz = ['customer_name', 'phone', 'city', 'service_type', 'technician_id', 'booked_at', 'price_text', 'technician_rating', 'status']
    kept = bookings.sort_values("booking_id").drop_duplicates(subset=biz, keep="first")
    return kept[["booking_id", "customer_name", "status"]]
```

## Lỗi thường gặp

- drop_duplicates() trên mọi cột → booking_id khác nhau nên không dòng nào bị bỏ
- keep='last' → giữ bản gửi lại thay vì bản gốc
- keep=False → bỏ luôn cả bản gốc

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
