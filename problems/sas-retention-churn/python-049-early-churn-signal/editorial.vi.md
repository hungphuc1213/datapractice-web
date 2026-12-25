## Hướng làm

1. Cộng hai giai đoạn theo tài khoản rồi map vào danh sách tài khoản.
2. Điền 0 cho chỗ không có lượt dùng. Im lặng là tín hiệu mạnh nhất.
3. `np.select` kiểm tra điều kiện từ trên xuống.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(accounts, weekly_usage):
    cut = pd.Timestamp("2026-06-01")
    recent = weekly_usage[weekly_usage["week_start"] >= cut].groupby("account")["actions"].sum()
    before = weekly_usage[weekly_usage["week_start"] < cut].groupby("account")["actions"].sum()
    d = accounts.copy()
    d["before"] = d["account"].map(before).fillna(0)
    d["recent"] = d["account"].map(recent).fillna(0)
    change = d["recent"] / d["before"].where(d["before"] > 0) - 1
    d["change_pct"] = (change * 100).round(1)
    d["days_to_renewal"] = (d["renewal_date"] - pd.Timestamp("2026-06-30")).dt.days
    falling = change <= -0.4
    d["risk"] = np.select([falling & (d["days_to_renewal"] <= 60), falling], ["Call this week", "Watch"], "OK")
    d["mrr_at_risk"] = d["mrr"].where(falling, 0)
    return d.sort_values(["mrr_at_risk", "account"], ascending=[False, True])[["account", "before", "recent", "change_pct", "days_to_renewal", "risk", "mrr_at_risk"]]
```

## Lỗi thường gặp

- Tài khoản không còn hoạt động thì không tính được thay đổi nên bị báo là OK
- Tài khoản giảm nào cũng khẩn cấp: đội không gọi xuể

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
