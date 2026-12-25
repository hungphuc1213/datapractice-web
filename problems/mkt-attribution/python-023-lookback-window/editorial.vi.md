## Hướng làm

1. Lọc theo tuổi trước, rồi giữ lần tiếp xúc cuối của mỗi khách.
2. `map` trả về NaN cho khách không có tiếp xúc.
3. Search và e-mail đến muộn, video đến sớm: xem kênh nào được lợi.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders, touches):
    m = orders.merge(touches, on="customer_id", how="left")
    age = m["ordered_at"] - m["touched_at"]
    res = {}
    for name, days in (("orders_7d", 7), ("orders_30d", 30)):
        last = m[age <= pd.Timedelta(days=days)].sort_values("touched_at").drop_duplicates("customer_id", keep="last")
        ch = orders["customer_id"].map(last.set_index("customer_id")["channel"]).fillna("Direct")
        res[name] = ch.value_counts()
    out = pd.DataFrame(res).fillna(0).astype(int).rename_axis("channel").reset_index()
    out["change"] = out["orders_30d"] - out["orders_7d"]
    return out.sort_values("channel")
```

## Lỗi thường gặp

- Làm mất đơn không có tiếp xúc
- Lấy lần tiếp xúc đầu trong window thay vì lần cuối
- Đếm mọi lần tiếp xúc nên một đơn bị tính nhiều lần

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
