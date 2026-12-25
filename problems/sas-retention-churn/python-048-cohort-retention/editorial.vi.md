## Hướng làm

1. `transform("min")` ghi tháng đầu tiên cạnh từng lần trả tiền.
2. Hiệu số tháng chính là tuổi.
3. Xác định mỗi cohort đã quan sát được đến tuổi nào.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(payments):
    d = payments.copy()
    first = d.groupby("account")["month"].transform("min")
    d["month_no"] = (d["month"].dt.year - first.dt.year) * 12 + d["month"].dt.month - first.dt.month
    d["cohort"] = first
    table = d.pivot_table(index="cohort", columns="month_no", values="account", aggfunc="nunique").reindex(columns=range(0, 6)).fillna(0)
    size = table[0]
    last = pd.Timestamp("2026-06-01")
    rows = []
    for c in table.index:
        for k in range(0, (last.year - c.year) * 12 + last.month - c.month + 1):
            rows.append((c, k, int(size[c]), int(table.loc[c, k]), round(table.loc[c, k] / size[c] * 100, 1)))
    return pd.DataFrame(rows, columns=["cohort", "month_no", "cohort_size", "paying", "retention_pct"])
```

## Lỗi thường gặp

- Ghi 0% cho tháng chưa diễn ra: cohort mới trông rất tệ
- Chia cho tháng liền trước thay vì quy mô ban đầu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
