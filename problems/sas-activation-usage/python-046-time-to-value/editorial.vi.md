## Hướng làm

1. Lấy giá trị nhỏ nhất theo từng người dùng trước khi nối.
2. Người không có sự kiện nhận NaN, và `median` bỏ qua NaN.
3. NaN <= 24 cho kết quả False, đúng điều bạn cần ở đây.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(signups, events):
    first = events[events["event"] == "first_report"].groupby("user_id")["event_at"].min()
    d = signups.copy()
    d["hours"] = (d["user_id"].map(first) - d["signed_up_at"]).dt.total_seconds() / 3600
    d["day1"] = d["hours"] <= 24
    out = d.groupby("company_size").agg(users=("user_id", "size"), reached=("hours", "count"), median_hours=("hours", "median"), within_24h_pct=("day1", "mean"))
    out["reached_pct"] = (out["reached"] / out["users"] * 100).round(1)
    out["median_hours"] = out["median_hours"].round(1)
    out["within_24h_pct"] = (out["within_24h_pct"] * 100).round(1)
    return out.reset_index()[["company_size", "users", "reached_pct", "median_hours", "within_24h_pct"]].sort_values("company_size")
```

## Lỗi thường gặp

- Dùng sự kiện ghi sau cùng thay vì đầu tiên
- Chia cho số người đã tới bước này: người im lặng biến mất

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
