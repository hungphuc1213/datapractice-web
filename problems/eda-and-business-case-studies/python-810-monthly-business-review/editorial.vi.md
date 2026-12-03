## Hướng làm

1. Gắn cho mỗi đơn tháng đặt và tháng đầu tiên của khách (`transform("min")`).
2. Một cột phụ chỉ giữ customer_id ở các đơn thuộc tháng đầu (`where`) giúp một lần named aggregation đếm khách mới bằng `nunique` (NaN bị bỏ qua).
3. Tính khách mua lại, AOV và tăng trưởng (`pct_change`) rồi làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(customers, orders):
    o = orders.copy()
    o["month"] = o["order_date"].dt.strftime("%Y-%m")
    o["first_month"] = o.groupby("customer_id")["month"].transform("min")
    o["new_id"] = o["customer_id"].where(o["month"] == o["first_month"])
    out = o.groupby("month", as_index=False).agg(revenue=("amount_usd", "sum"), orders=("order_id", "count"),
                                                 customers=("customer_id", "nunique"), new_customers=("new_id", "nunique"))
    out["returning_customers"] = out["customers"] - out["new_customers"]
    out["aov"] = (out["revenue"] / out["orders"]).round(2)
    out["revenue_growth_pct"] = (out["revenue"].pct_change() * 100).round(1)
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("month")[["month", "revenue", "orders", "customers", "new_customers", "returning_customers", "aov", "revenue_growth_pct"]]
```

## Lỗi thường gặp

- Định nghĩa khách mới theo tháng đăng ký thay vì tháng đơn đầu tiên
- AOV chia cho số khách thay vì số đơn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
