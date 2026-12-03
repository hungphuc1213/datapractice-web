## Hướng làm

1. Tổng hợp chi tiêu theo khách trước, rồi left merge vào `customers` để khách chưa mua vẫn còn với chi tiêu NaN.
2. `count` trên cột chi tiêu đếm số khách đã mua (không thiếu), `count` trên customer_id đếm số đăng ký.
3. Tính các tỉ lệ từ giá trị chưa làm tròn, rồi làm tròn và sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(customers, orders):
    spend = orders.groupby("customer_id", as_index=False)["amount_usd"].sum()
    c = customers.merge(spend, on="customer_id", how="left")
    out = c.groupby("acquisition_channel", as_index=False).agg(
        signups=("customer_id", "count"), buyers=("amount_usd", "count"), revenue=("amount_usd", "sum"))
    out["conversion_pct"] = (out["buyers"] / out["signups"] * 100).round(1)
    out["revenue_per_signup"] = (out["revenue"] / out["signups"]).round(2)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue_per_signup", ascending=False)[["acquisition_channel", "signups", "buyers", "conversion_pct", "revenue", "revenue_per_signup"]]
```

## Lỗi thường gặp

- Inner merge → khách không có đơn biến mất, chuyển đổi luôn 100%
- Left merge đơn thô → khách mua lại bị tính nhiều lần là khách đăng ký

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
