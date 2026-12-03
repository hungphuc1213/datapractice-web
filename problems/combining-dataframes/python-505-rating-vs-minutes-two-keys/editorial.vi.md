## Hướng làm

1. Tổng hợp phiên xem thành mỗi (người dùng, nội dung) một dòng **trước** khi merge, nếu không mỗi đánh giá bị lặp theo số phiên.
2. `on=["user_id", "title_id"]` khớp trên cả hai cột cùng lúc.
3. Điền 0 cho số phút thiếu và ép sang int.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, ratings):
    watched = watch_sessions.groupby(["user_id", "title_id"], as_index=False)["minutes_watched"].sum()
    out = ratings.merge(watched, on=["user_id", "title_id"], how="left")
    out["minutes"] = out["minutes_watched"].fillna(0).astype(int)
    return out[["user_id", "title_id", "rating", "minutes"]]
```

## Lỗi thường gặp

- Chỉ merge theo title_id → mỗi đánh giá nhận số phút của mọi người xem nội dung đó
- Merge phiên xem thô → mỗi phiên một dòng đánh giá (đánh giá bị nhân bản)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
