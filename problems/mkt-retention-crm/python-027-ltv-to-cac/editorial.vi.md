## Hướng làm

1. `nunique` đếm số khách.
2. Làm việc trên index `channel` để pandas tự khớp dữ liệu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(channel_cost, orders):
    g = orders.groupby("channel")
    out = channel_cost.copy().set_index("channel")
    n = g["customer_id"].nunique()
    out["customers"] = n
    out["cac"] = (out["acquisition_cost"] / n).round(0)
    out["ltv_12m"] = (g["contribution"].sum() / n).round(0)
    out["ltv_to_cac"] = (g["contribution"].sum() / out["acquisition_cost"]).round(2)
    first = orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum()
    out["paid_by_first_order"] = np.where(first.reindex(out.index) >= out["acquisition_cost"], "yes", "no")
    return out.reset_index().sort_values("channel")[["channel", "customers", "cac", "ltv_12m", "ltv_to_cac", "paid_by_first_order"]]
```

## Lỗi thường gặp

- Chia cho số đơn thay vì số khách: CAC và LTV đều quá nhỏ
- Chỉ lấy tháng đầu làm giá trị của khách

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
