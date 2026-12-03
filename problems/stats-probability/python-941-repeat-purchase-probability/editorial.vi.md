## Hướng làm

1. Đếm số đơn của từng khách bằng `groupby('customer_id')`.
2. Không gian mẫu là tập khách hàng, nên mẫu số là số khách hàng.
3. Đếm số khách có từ 2 đơn, chia và làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    per_customer = orders.groupby("customer_id")["order_id"].count()
    customers = len(per_customer)
    repeat = int((per_customer >= 2).sum())
    return pd.DataFrame(
        {"customers": [customers], "repeat_customers": [repeat], "repeat_rate": [round(repeat / customers, 4)]}
    )
```

## Lỗi thường gặp

- Chia cho số đơn thay vì số khách hàng
- Đếm khách có nhiều hơn 2 đơn (> 2) thay vì từ 2 đơn trở lên

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
