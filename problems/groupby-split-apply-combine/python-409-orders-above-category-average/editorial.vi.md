## Hướng làm

1. Lọc đơn đã giao.
2. `transform("mean")` đặt trung bình của mỗi ngành lên mọi dòng của ngành đó.
3. So sánh từng dòng, giữ đơn lớn hơn và sắp với chiều trộn bằng `ascending=[True, False, True]`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    avg = d.groupby("category")["gross_amount"].transform("mean")
    d["category_avg"] = avg.round(2)
    out = d[d["gross_amount"] > avg]
    return out.sort_values(["category", "gross_amount", "order_id"], ascending=[True, False, True])[["order_id", "category", "gross_amount", "category_avg"]]
```

## Lỗi thường gặp

- So với trung bình chung → đơn Electronics luôn vượt
- Tính trung bình trên mọi trạng thái trước khi lọc

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
