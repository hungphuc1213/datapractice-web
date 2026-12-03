## Hướng làm

1. `order_date` là cột datetime nên có thể so sánh với chuỗi ngày.
2. `Series.between(a, b)` mặc định tính cả hai đầu.
3. Kết hợp ba điều kiện bằng `&` và sắp xếp bằng `sort_values(["order_date", "order_id"])`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    m = (orders["order_date"].between("2026-02-01", "2026-02-14")
         & (orders["quantity"] >= 2)
         & orders["payment_method"].isin(["card", "mobile"]))
    out = orders.loc[m, ["order_id", "order_date", "store_id", "quantity", "payment_method"]]
    return out.sort_values(["order_date", "order_id"])
```

## Lỗi thường gặp

- Dùng < 2026-02-14 → mất ngày cuối
- quantity > 2 → mất đơn 2 ly
- Quên lọc thanh toán → đơn tiền mặt xuất hiện

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
