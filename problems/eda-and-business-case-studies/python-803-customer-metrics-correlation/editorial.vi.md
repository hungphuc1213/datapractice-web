## Hướng làm

1. Tổng hợp thành mỗi khách một dòng bằng named aggregation.
2. `DataFrame.corr()` tính tương quan Pearson từng cặp giữa các cột số.
3. Làm tròn và chuyển nhãn dòng thành cột `metric`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    c = orders.groupby("customer_id").agg(orders=("order_id", "count"), avg_amount=("amount_usd", "mean"), total_spend=("amount_usd", "sum"))
    m = c.corr().round(3)
    return m.rename_axis("metric").reset_index()
```

## Lỗi thường gặp

- Dùng Spearman thay vì Pearson
- Tính tương quan ở cấp đơn thay vì cấp khách hàng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
