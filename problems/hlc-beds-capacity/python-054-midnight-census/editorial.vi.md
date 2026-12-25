## Hướng làm

1. Tạo đủ các ngày bằng `pd.date_range`.
2. Kiểm tra kết quả: census hôm nay = census hôm qua + nhập viện − xuất viện.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(stays, wards):
    rows = []
    for w in wards.itertuples():
        s = stays[stays["ward"] == w.ward]
        for d in pd.date_range("2026-06-01", "2026-06-14"):
            census = ((s["admitted_on"] <= d) & (s["discharged_on"].isna() | (s["discharged_on"] > d))).sum()
            rows.append((w.ward, d, int((s["admitted_on"] == d).sum()), int((s["discharged_on"] == d).sum()), int(census), int(w.beds - census)))
    return pd.DataFrame(rows, columns=["ward", "day", "admissions", "discharges", "census", "free_beds"]).sort_values(["ward", "day"])
```

## Lỗi thường gặp

- Đếm cả bệnh nhân đã ra viện trong ngày
- Bỏ mất bệnh nhân chưa có ngày xuất viện

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
