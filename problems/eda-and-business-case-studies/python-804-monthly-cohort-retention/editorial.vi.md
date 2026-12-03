## Hướng làm

1. `dt.to_period("M")` biến ngày thành kỳ tháng; cohort là kỳ nhỏ nhất theo khách (`transform("min")`).
2. Trừ hai kỳ cho ra một khoảng lệch; `.n` là số tháng.
3. Đếm số khách khác nhau theo (cohort, month_index), `unstack(fill_value=0)`, và chia mỗi dòng cho cột tháng 0 bằng `div(..., axis=0)`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders, customers):
    d = orders[["customer_id", "order_date"]].copy()
    d["order_month"] = d["order_date"].dt.to_period("M")
    d["cohort"] = d.groupby("customer_id")["order_month"].transform("min")
    d["month_index"] = (d["order_month"] - d["cohort"]).apply(lambda p: p.n)
    active = d.groupby(["cohort", "month_index"])["customer_id"].nunique().unstack(fill_value=0)
    active = active.reindex(columns=range(active.columns.max() + 1), fill_value=0)  # no gap in m0..mN
    ret = active.div(active[0], axis=0).mul(100).round(1)
    ret.columns = [f"m{c}" for c in ret.columns]
    ret.index = ret.index.astype(str)
    return ret.rename_axis("cohort").reset_index()
```

## Lỗi thường gặp

- Dùng tháng đăng ký làm cohort thay vì tháng đơn đầu tiên
- Đếm đơn thay vì số khách khác nhau

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
