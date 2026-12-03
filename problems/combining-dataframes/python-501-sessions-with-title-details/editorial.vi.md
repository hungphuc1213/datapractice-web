## Hướng làm

1. `left.merge(right, on="khóa", how="inner")` chỉ giữ khóa có ở cả hai bảng.
2. Phiên có `title_id` không nằm trong `titles` biến mất, đúng yêu cầu.
3. Chọn các cột kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    out = watch_sessions.merge(titles, on="title_id", how="inner")
    return out[["session_id", "user_id", "title_name", "genre", "minutes_watched"]]
```

## Lỗi thường gặp

- Left merge → phiên của nội dung đã gỡ vẫn còn với tên NaN
- Outer merge → nội dung không ai xem xuất hiện thành phiên rỗng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
