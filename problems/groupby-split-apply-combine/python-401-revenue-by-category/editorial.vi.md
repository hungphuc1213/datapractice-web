## Hướng làm

1. Lọc đơn đã giao trước.
2. `groupby("category", as_index=False)["gross_amount"].sum()` cho mỗi ngành một dòng, `category` là cột thường.
3. Đổi tên, làm tròn và sắp giảm dần.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    delivered = orders[orders["status"] == "delivered"]
    out = delivered.groupby("category", as_index=False)["gross_amount"].sum()
    out = out.rename(columns={"gross_amount": "revenue"})
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue", ascending=False)
```

## Lỗi thường gặp

- Không lọc đơn đã giao → đơn hủy và hoàn được tính vào doanh thu
- Sắp tăng dần thay vì từ cao xuống thấp

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
