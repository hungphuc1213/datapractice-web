## Hướng làm

1. Tính bằng phút để tránh số lẻ.
2. `left // minutes` cho số ca nguyên xếp vừa.
3. Trừ bớt thời gian còn lại ở mỗi vòng lặp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(procedures, theatre):
    d = procedures.copy()
    d["margin"] = d["payment"] - d["variable_cost"]
    d["per_hour"] = d["margin"] / (d["theatre_min"] / 60)
    d = d.sort_values(["per_hour", "procedure"], ascending=[False, True]).reset_index(drop=True)
    left = int(theatre["hours_available"].iloc[0]) * 60
    cases = []
    for row in d.itertuples():
        k = min(row.waiting_patients, left // row.theatre_min)
        left -= k * row.theatre_min
        cases.append(k)
    d["cases"] = cases
    d["total_margin"] = d["cases"] * d["margin"]
    d["margin_per_hour"] = d["per_hour"].round(0)
    return d[["procedure", "margin", "margin_per_hour", "cases", "total_margin"]]
```

## Lỗi thường gặp

- Bắt đầu từ loại lãi nhiều nhất mỗi ca và dùng hết phòng mổ
- Xếp nhiều ca hơn số bệnh nhân đang chờ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
