## Hướng làm

1. Sắp xếp, đánh số bằng `cumcount` và đếm bằng `transform("size")`.
2. Xử lý riêng trường hợp 1 và 2 lần.
3. Kiểm tra: cột doanh thu cộng lại bằng tổng đơn hàng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders, touches):
    t = touches.sort_values(["order_id", "touched_at"]).merge(orders, on="order_id")
    g = t.groupby("order_id")["channel"]
    n, k = g.transform("size"), g.cumcount()
    w = np.where(n == 1, 1.0, np.where(n == 2, 0.5, np.where((k == 0) | (k == n - 1), 0.4, 0.2 / (n - 2).clip(lower=1))))
    t["revenue"] = t["amount"] * w
    out = t.groupby("channel", as_index=False).agg(touches=("revenue", "size"), revenue=("revenue", "sum"))
    out["share_pct"] = (out["revenue"] / out["revenue"].sum() * 100).round(2)
    out["revenue"] = out["revenue"].round(0)
    return out.sort_values("channel")
```

## Lỗi thường gặp

- Quên sắp xếp theo thời gian: lần đầu và lần cuối là ngẫu nhiên
- Cho hành trình hai lần tiếp xúc 40% + 40%: mất 20% giá trị đơn
- Cho mỗi lần ở giữa 20%: hành trình dài vượt 100%

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
