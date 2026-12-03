## Hướng làm

1. `g.size()` đếm số dòng mỗi nhóm, kể cả giá trị thiếu.
2. `g["discount"].count()` chỉ đếm discount không thiếu.
3. Đưa cả hai Series vào một DataFrame, `reset_index()`, rồi tính tỉ lệ.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")
    out = pd.DataFrame({"orders": g.size(), "voucher_orders": g["discount"].count()}).reset_index()
    out["voucher_rate_pct"] = (out["voucher_orders"] / out["orders"] * 100).round(1)
    return out
```

## Lỗi thường gặp

- Dùng count trên discount cho mọi đơn → dòng NaN biến mất, tỉ lệ luôn là 100
- Dùng size cho đơn có voucher → discount NaN cũng được đếm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
