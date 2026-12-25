## Hướng làm

1. Sắp xếp theo tháng trước khi dùng `rolling(3)`.
2. `dt.days_in_month` cho 28, 30 hoặc 31.
3. Chia số dư cho doanh thu mỗi ngày.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(months):
    d = months.sort_values("month").reset_index(drop=True)
    days = d["month"].dt.days_in_month
    per_day = d["net_revenue"].rolling(3).sum() / days.rolling(3).sum()
    d["days_in_ar"] = (d["receivables_end"] / per_day).round(1)
    d["collection_pct"] = (d["cash_collected"].cumsum() / d["net_revenue"].cumsum() * 100).round(1)
    raw = d["receivables_end"] / per_day
    d["trend"] = np.select([raw.diff().isna(), raw.diff() > 0], ["", "slower"], "faster")
    return d[["month", "days_in_ar", "collection_pct", "trend"]]
```

## Lỗi thường gặp

- Tính cửa sổ trượt trên các tháng chưa sắp xếp
- Chỉ dùng doanh thu tháng này: một tháng cao che mất việc trả chậm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
