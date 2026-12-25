## Hướng làm

1. Trừ hai cột ngày rồi lấy `.dt.days`.
2. `groupby(...)[...].quantile(q)` trả về một giá trị mỗi khu vực.
3. Tỷ trọng thời gian là tỷ số giữa hai tổng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(shipments):
    s = shipments.dropna(subset=["delivered_date"]).copy()
    s["lead"] = (s["delivered_date"] - s["order_date"]).dt.days
    s["warehouse"] = (s["handover_date"] - s["order_date"]).dt.days
    g = s.groupby("region")
    out = pd.DataFrame({
        "delivered_orders": g.size(),
        "p50_days": g["lead"].quantile(0.5).round(1),
        "p90_days": g["lead"].quantile(0.9).round(1),
        "warehouse_share_pct": (g["warehouse"].sum() / g["lead"].sum() * 100).round(2),
    }).reset_index()
    return out.sort_values(["p90_days", "region"], ascending=[False, True])
```

## Lỗi thường gặp

- Dùng trung bình, vốn bị vài đơn quá trễ kéo lên
- Dùng giá trị lớn nhất thay cho phân vị 90
- Lấy trung bình tỷ lệ từng đơn thay vì chia hai tổng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
