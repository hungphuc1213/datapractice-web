## Hướng làm

1. Tổng hợp theo khách: ngày đơn cuối, số đơn, tổng giá trị; sắp theo `customer_id` để phân định bằng nhau có tính xác định.
2. Recency tính bằng ngày = `(ref - last).dt.days`. Frequency có nhiều giá trị bằng nhau, vì vậy cần `rank(method="first")` trước `qcut`.
3. Đảo dấu recency (âm) để khách gần đây được xếp hạng cao, rồi ghép ba điểm thành văn bản.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    ref = orders["order_date"].max() + pd.Timedelta(days=1)
    c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("order_id", "count"), monetary=("amount_usd", "sum")).sort_index()
    c["recency_days"] = (ref - c["last"]).dt.days
    score = lambda x: pd.qcut(x.rank(method="first"), 3, labels=[1, 2, 3]).astype(int)
    c["r_score"] = score(-c["recency_days"])
    c["f_score"] = score(c["frequency"])
    c["m_score"] = score(c["monetary"])
    c["monetary"] = c["monetary"].round(2)
    c["rfm"] = c["r_score"].astype(str) + c["f_score"].astype(str) + c["m_score"].astype(str)
    return c.reset_index()[["customer_id", "recency_days", "frequency", "monetary", "r_score", "f_score", "m_score", "rfm"]]
```

## Lỗi thường gặp

- Chấm recency không đảo dấu → khách gần đây nhất bị điểm 1
- Ngày tham chiếu = ngày đơn mới nhất thay vì ngày sau đó → recency lệch một

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
