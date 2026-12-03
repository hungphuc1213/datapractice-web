## Hướng làm

1. Bỏ trùng các user_id đã xem để merge không nhân bản người dùng.
2. `indicator=True` thêm cột `_merge`: `'both'`, `'left_only'` hoặc `'right_only'`.
3. Các dòng `'left_only'` là người dùng không khớp: đó là anti-join. (`users[~users["user_id"].isin(...)]` là cách viết tắt tương đương.)

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(users, watch_sessions):
    watched = watch_sessions[["user_id"]].drop_duplicates()
    m = users.merge(watched, on="user_id", how="left", indicator=True)
    return m.loc[m["_merge"] == "left_only", ["user_id", "country", "plan"]]
```

## Lỗi thường gặp

- Inner merge → trả về người ĐÃ xem
- Giữ _merge == 'both' → ra tập ngược lại

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
