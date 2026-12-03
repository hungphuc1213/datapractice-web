## Hướng làm

1. Tổng hợp phiên xem theo nội dung trước, rồi left merge kết quả vào `titles` để mọi nội dung đều được giữ.
2. Nội dung không có phiên xem nhận NaN; `fillna(0)` và `astype(int)` (NaN ép cột thành số thực).
3. Sắp giảm dần theo số phút, tăng dần theo mã.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(titles, watch_sessions):
    agg = watch_sessions.groupby("title_id", as_index=False).agg(sessions=("session_id", "count"), total_minutes=("minutes_watched", "sum"))
    out = titles[["title_id", "title_name"]].merge(agg, on="title_id", how="left")
    out[["sessions", "total_minutes"]] = out[["sessions", "total_minutes"]].fillna(0).astype(int)
    return out.sort_values(["total_minutes", "title_id"], ascending=[False, True])
```

## Lỗi thường gặp

- Inner merge → nội dung không ai xem biến mất
- Đếm dòng sau left merge bằng size → nội dung không ai xem được 1 phiên

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
