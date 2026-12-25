## Hướng làm

1. Mỗi khách một dòng, sắp theo `customer_id`.
2. Viết một hàm nhỏ và dùng ba lần.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    end = pd.Timestamp("2026-06-30")
    c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("amount", "size"), monetary=("amount", "sum")).reset_index()
    c["recency_days"] = (end - c["last"]).dt.days
    def score(s):
        return np.ceil(s.rank(method="first") / len(s) * 5).astype(int)
    c = c.sort_values("customer_id")
    c["r"] = 6 - score(c["recency_days"])
    c["f"] = score(c["frequency"])
    c["m"] = score(c["monetary"])
    c["rfm"] = c["r"].astype(str) + c["f"].astype(str) + c["m"].astype(str)
    return c[["customer_id", "recency_days", "frequency", "monetary", "rfm"]]
```

## Lỗi thường gặp

- Cho 5 điểm khách im lặng lâu nhất
- Dùng hạng trung bình: nhiều khách bằng nhau nhận cùng điểm, các nhóm không đều

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
