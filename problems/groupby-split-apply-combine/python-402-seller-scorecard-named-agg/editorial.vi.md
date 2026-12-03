## Hướng làm

1. Named aggregation: `.agg(tên_mới=("cột", "hàm"), ...)` tạo nhiều cột kết quả với tên tự đặt trong một lần gọi.
2. `"nunique"` đếm giá trị khác nhau; `"count"` đếm mọi giá trị không thiếu.
3. Làm tròn trung bình sau đó.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    out = orders.groupby("seller_id", as_index=False).agg(
        orders=("order_id", "count"),
        customers=("customer_id", "nunique"),
        avg_items=("items", "mean"),
        max_order=("gross_amount", "max"),
    )
    out["avg_items"] = out["avg_items"].round(2)
    return out
```

## Lỗi thường gặp

- Đếm khách bằng count → khách mua lại bị tính nhiều lần
- Cộng items thay vì tính trung bình

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
