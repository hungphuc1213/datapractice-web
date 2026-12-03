## Hướng làm

1. Trước tiên tạo mỗi khách một dòng; `("is_subscription", "any")` là True nếu có bất kỳ đơn nào là gói đăng ký.
2. Gắn nhãn phân khúc bằng `np.where`.
3. Tổng hợp khách theo phân khúc: trung bình và trung vị của các cột theo khách.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), spend=("amount_usd", "sum"), sub=("is_subscription", "any"))
    c["segment"] = np.where(c["sub"], "Subscriber", "One-off")
    out = c.groupby("segment", as_index=False).agg(customers=("orders", "size"), avg_orders=("orders", "mean"),
                                                    avg_spend=("spend", "mean"), median_spend=("spend", "median"))
    out[["avg_orders", "avg_spend", "median_spend"]] = out[["avg_orders", "avg_spend", "median_spend"]].round(2)
    return out.sort_values("segment")
```

## Lỗi thường gặp

- Phân khúc theo đơn thay vì theo khách → một khách có thể nằm ở cả hai phân khúc
- Lấy trung bình giá trị đơn thay vì chi tiêu theo khách

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
