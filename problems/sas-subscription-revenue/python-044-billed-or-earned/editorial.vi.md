## Hướng làm

1. Đếm số tháng từ lúc hóa đơn bắt đầu đến tháng báo cáo.
2. Hóa đơn còn hiệu lực khi số tháng này nằm từ 0 đến `months_covered` − 1.
3. Phần còn lại sau tháng này là doanh thu chưa thực hiện.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(invoices):
    d = invoices.copy()
    months = pd.date_range("2026-01-01", "2026-06-01", freq="MS")
    d["per_month"] = d["amount"] / d["months_covered"]
    rows = []
    for m in months:
        age = (m.year - d["period_start"].dt.year) * 12 + m.month - d["period_start"].dt.month
        running = (age >= 0) & (age < d["months_covered"])
        left = (d["months_covered"] - age - 1).clip(lower=0).where(age >= 0, 0)
        rows.append((m, d.loc[age == 0, "amount"].sum(), d.loc[running, "per_month"].sum(), (d["per_month"] * left).sum()))
    out = pd.DataFrame(rows, columns=["month", "billed", "revenue", "deferred_end"])
    return out.round({"billed": 0, "revenue": 0, "deferred_end": 0})
```

## Lỗi thường gặp

- Ghi toàn bộ hóa đơn vào tháng đầu tiên
- Bỏ quên hóa đơn năm của 2025 vẫn còn hiệu lực

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
