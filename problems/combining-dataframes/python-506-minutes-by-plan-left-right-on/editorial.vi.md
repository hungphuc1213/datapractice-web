## Hướng làm

1. `validate="many_to_one"` khiến pandas báo lỗi nếu `users` có `user_id` bị trùng; đây là bước kiểm tra an toàn rẻ cho phép nối.
2. Sau khi merge mỗi phiên mang gói và quốc gia của người dùng.
3. Nhóm theo cả hai khóa, đếm người dùng khác nhau bằng `nunique`, rồi chia.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, users):
    m = watch_sessions.merge(users, on="user_id", how="inner", validate="many_to_one")
    out = m.groupby(["plan", "country"], as_index=False).agg(viewers=("user_id", "nunique"), minutes=("minutes_watched", "sum"))
    out["minutes_per_viewer"] = (out["minutes"] / out["viewers"]).round(1)
    return out.sort_values(["plan", "country"])
```

## Lỗi thường gặp

- Đếm phiên thay vì người xem khác nhau → ra số phút mỗi phiên, không phải mỗi người
- Chia cho mọi thuê bao của nhóm, kể cả người chưa từng xem

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
