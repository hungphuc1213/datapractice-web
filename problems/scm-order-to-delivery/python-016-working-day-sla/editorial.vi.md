## Hướng làm

1. `np.busday_count(start, end, holidays=…)` đếm số ngày làm việc.
2. Hàm cần ngày kiểu `datetime64[D]`: dùng `.values.astype('datetime64[D]')`.
3. Merge giới hạn của từng dịch vụ rồi so sánh.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(shipments, holidays, sla):
    d = shipments.merge(sla, on="service")
    a, b = d["pickup_date"].values.astype("datetime64[D]"), d["delivered_date"].values.astype("datetime64[D]")
    d["days"] = np.busday_count(a, b, holidays=holidays["holiday"].values.astype("datetime64[D]"))
    d["ok"] = d["days"] <= d["max_days"]
    g = d.groupby("service").agg(shipments=("shipment_id", "count"), avg_working_days=("days", "mean"), on_time=("ok", "sum")).reset_index()
    g["avg_working_days"] = g["avg_working_days"].round(2)
    g["sla_pct"] = (g["on_time"] / g["shipments"] * 100).round(2)
    return g.sort_values("service")
```

## Lỗi thường gặp

- Đếm cả cuối tuần và ngày lễ
- Đã trừ cuối tuần nhưng quên ngày lễ
- Đòi hỏi ít ngày hơn giới hạn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
