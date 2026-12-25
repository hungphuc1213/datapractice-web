## Hướng làm

1. Sắp xếp theo tháng trước khi `cumsum`.
2. Lọc các dòng đã đủ bù chi phí rồi lấy tháng nhỏ nhất.
3. `map` để lại `NaN` cho kênh chưa hoàn vốn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(channels, monthly_margin):
    m = monthly_margin.sort_values(["channel", "month_no"])
    m = m.merge(channels, on="channel")
    m["cum"] = m.groupby("channel")["contribution"].cumsum()
    paid = m[m["cum"] >= m["marketing_cost"]].groupby("channel")["month_no"].min()
    total = m.groupby("channel")["contribution"].sum()
    out = channels.copy()
    out["cac"] = (out["marketing_cost"] / out["new_customers"]).round(0)
    out["ltv_6m"] = (out["channel"].map(total) / out["new_customers"]).round(0)
    out["ltv_to_cac"] = (out["channel"].map(total) / out["marketing_cost"]).round(2)
    out["payback_month"] = out["channel"].map(paid)
    return out[["channel", "cac", "ltv_6m", "ltv_to_cac", "payback_month"]].sort_values("channel")
```

## Lỗi thường gặp

- So từng tháng riêng lẻ với chi phí
- Cộng dồn xuyên qua các kênh nên kênh sau được hưởng tiền của kênh trước
- Lấy trung bình tháng làm giá trị sáu tháng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
