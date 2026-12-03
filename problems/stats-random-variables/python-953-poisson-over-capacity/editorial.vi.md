## Hướng làm

1. Quá tải nghĩa là nhiều đơn hơn năng lực: P(X > c) = 1 − P(X ≤ c).
2. `range(c + 1)` bao gồm cả c.
3. Nhân xác suất mỗi giờ với số giờ mở cửa để ra số lần kỳ vọng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


import math


def solve(kitchens):
    rows = []
    for _, r in kitchens.iterrows():
        lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
        p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c + 1))
        rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 84, 1)})
    return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
```

## Lỗi thường gặp

- Tính P(X ≥ capacity): bếp nhận đúng bằng năng lực thì chưa quá tải
- Nhân với 12 (một ngày) thay vì 84 giờ mỗi tuần

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
