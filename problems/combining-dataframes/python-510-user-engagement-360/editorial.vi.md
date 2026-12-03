## Hướng làm

1. Tổng hợp mỗi bảng sự kiện thành **mỗi người dùng một dòng** trước; merge hai bảng một-nhiều thô sẽ nhân số dòng (mỗi phiên × mỗi đánh giá).
2. Left merge cả hai bảng tóm tắt vào `users` để giữ mọi người; điền 0 cho các số đếm và giữ `avg_rating` là thiếu.
3. Gán phân khúc bằng `np.select` theo thứ tự ưu tiên và sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(users, watch_sessions, ratings):
    w = watch_sessions.groupby("user_id", as_index=False).agg(sessions=("session_id", "count"), minutes=("minutes_watched", "sum"))
    r = ratings.groupby("user_id", as_index=False).agg(ratings_given=("rating", "count"), avg_rating=("rating", "mean"))
    out = users[["user_id", "plan"]].merge(w, on="user_id", how="left").merge(r, on="user_id", how="left")
    for c in ["sessions", "minutes", "ratings_given"]:
        out[c] = out[c].fillna(0).astype(int)
    out["avg_rating"] = out["avg_rating"].round(2)
    out["segment"] = np.select([out["sessions"] == 0, out["ratings_given"] >= 3, out["minutes"] >= 300],
                               ["Inactive", "Critic", "Binger"], default="Casual")
    return out.sort_values("user_id")[["user_id", "plan", "sessions", "minutes", "ratings_given", "avg_rating", "segment"]]
```

## Lỗi thường gặp

- Merge phiên và đánh giá thô trước khi tổng hợp → các dòng nhiều-nhiều làm phình mọi con số
- Inner merge với phiên xem → người dùng không hoạt động biến mất

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
