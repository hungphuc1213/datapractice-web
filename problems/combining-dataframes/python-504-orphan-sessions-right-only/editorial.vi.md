## Hướng làm

1. Đặt `titles` bên trái và `watch_sessions` bên phải với `how="right"` (hoặc đổi chỗ hai bảng và dùng left).
2. Với `indicator=True`, phiên xem không có nội dung khớp mang giá trị `'right_only'`.
3. Chọn các cột của phiên xem.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    m = titles[["title_id"]].merge(watch_sessions, on="title_id", how="right", indicator=True)
    return m.loc[m["_merge"] == "right_only", ["session_id", "title_id", "minutes_watched"]]
```

## Lỗi thường gặp

- Giữ left_only → ra nội dung không có phiên xem thay vì phiên xem không có nội dung
- Tìm tên thiếu sau inner merge → các phiên mồ côi đã bị loại từ trước

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
