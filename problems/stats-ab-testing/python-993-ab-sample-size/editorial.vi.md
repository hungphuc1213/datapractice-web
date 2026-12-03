## Hướng làm

1. Đổi MDE tương đối thành tuyệt đối: p2 − p1 = p1 × relative_mde.
2. Baseline nhỏ và mức tăng nhỏ cần rất nhiều người dùng: n tăng theo 1 / MDE².
3. Làm tròn lên (`math.ceil`): không thể lấy một phần người dùng, và làm tròn xuống sẽ mất power.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


import math


def solve(experiments):
    rows = []
    for _, r in experiments.iterrows():
        p1 = float(r["baseline_rate"])
        p2 = p1 * (1 + float(r["relative_mde"]))
        n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
        rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                     "days_needed": math.ceil(2 * n / int(r["daily_users"]))})
    return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
```

## Lỗi thường gặp

- Dùng relative_mde như chênh lệch tuyệt đối (MDE = 0.1 thay vì p1 × 0.1)
- Tính số ngày chỉ cho một nhóm (n_per_group / daily_users)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
