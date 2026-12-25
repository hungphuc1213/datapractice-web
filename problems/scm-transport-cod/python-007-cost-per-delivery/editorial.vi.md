## Hướng làm

1. Cộng chi phí riêng trên `routes`, trước khi merge.
2. Đếm đơn khác nhau: một đơn có thể nằm trên nhiều tuyến.
3. Chia cho kết quả (đơn giao được), không chia cho hoạt động (điểm dừng).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(routes, stops):
    s = stops.merge(routes[["route_id", "hub"]], on="route_id")
    cost = routes.groupby("hub")["route_cost"].sum()
    g = s.groupby("hub")
    orders = g["order_id"].nunique()
    done = s[s["outcome"] == "delivered"].groupby("hub")["order_id"].nunique()
    first = s[(s["attempt_no"] == 1) & (s["outcome"] == "delivered")].groupby("hub")["order_id"].nunique()
    out = pd.DataFrame({
        "orders": orders, "delivered_orders": done,
        "first_attempt_pct": (first / orders * 100).round(2),
        "cost_per_delivery": (cost / done).round(0),
    }).reset_index()
    return out.sort_values(["cost_per_delivery", "hub"], ascending=[False, True])
```

## Lỗi thường gặp

- Cộng chi phí sau khi merge: tuyến có 10 điểm dừng bị trả tiền 10 lần
- Chia cho mọi điểm dừng nên lần giao thất bại trông như có ích
- Chia số đơn giao được lần đầu cho mọi lần giao

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
