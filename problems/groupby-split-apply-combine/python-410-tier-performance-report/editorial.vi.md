## Hướng làm

1. Map hạng vào mọi đơn, giữ mọi trạng thái (tỉ lệ hủy cần chúng).
2. Chuẩn bị cột phụ: boolean `is_cancelled` (trung bình của nó là tỉ lệ hủy) và giá trị ròng bằng 0 cho đơn không được giao.
3. Một lần named aggregation theo hạng, rồi tính `net_per_seller` từ tổng chưa làm tròn và làm tròn tất cả ở cuối.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders.copy()
    d["tier"] = d["seller_id"].map(sellers.set_index("seller_id")["tier"])
    d["is_cancelled"] = d["status"] == "cancelled"
    d["delivered_net"] = np.where(d["status"] == "delivered", d["gross_amount"] - d["discount"].fillna(0), 0.0)
    out = d.groupby("tier", as_index=False).agg(
        sellers=("seller_id", "nunique"), orders=("order_id", "count"),
        cancel_rate_pct=("is_cancelled", "mean"), delivered_net=("delivered_net", "sum"))
    out["net_per_seller"] = (out["delivered_net"] / out["sellers"]).round(2)
    out["cancel_rate_pct"] = (out["cancel_rate_pct"] * 100).round(1)
    out["delivered_net"] = out["delivered_net"].round(2)
    return out.sort_values("net_per_seller", ascending=False)
```

## Lỗi thường gặp

- Lọc đơn đã giao trước → tỉ lệ hủy luôn bằng 0 và số đơn bị thu hẹp
- Đếm mọi người bán của hạng, kể cả người không có đơn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
