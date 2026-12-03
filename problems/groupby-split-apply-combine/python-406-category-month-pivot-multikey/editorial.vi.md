## Hướng làm

1. `dt.strftime("%Y-%m")` định dạng cột ngày thành văn bản năm-tháng.
2. discount thiếu nghĩa là 0, nên dùng `fillna(0)` trước khi trừ: `x - NaN` là NaN, và `sum()` bỏ qua NaN mà không báo.
3. `groupby(["category", "month"], as_index=False)` nhóm theo cả hai khóa và giữ chúng thành cột.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    d["month"] = d["order_date"].dt.strftime("%Y-%m")
    d["net"] = d["gross_amount"] - d["discount"].fillna(0)
    out = d.groupby(["category", "month"], as_index=False)["net"].sum().rename(columns={"net": "net_revenue"})
    out["net_revenue"] = out["net_revenue"].round(2)
    return out.sort_values(["category", "month"])
```

## Lỗi thường gặp

- Không fillna(0) → đơn không voucher thành NaN và sum() âm thầm bỏ qua
- Quên trừ giảm giá

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
