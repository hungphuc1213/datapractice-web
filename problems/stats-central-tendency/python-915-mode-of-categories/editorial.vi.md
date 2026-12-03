## Hướng làm

1. `Series.mode()` trả về mọi giá trị phổ biến nhất, đã sắp xếp; `.min()` giữ giá trị đứng đầu theo bảng chữ cái.
2. Tỷ trọng của mode = mean của cột boolean `payment == top`.
3. Dùng median cho thang thứ bậc 1-5.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for region, g in orders.groupby("region"):
        top = g["payment"].mode().min()   # most frequent; ties -> alphabetically first
        rows.append({
            "region": region,
            "top_payment": top,
            "top_share_pct": round((g["payment"] == top).mean() * 100, 1),
            "median_rating": float(g["rating"].median()),
        })
    return pd.DataFrame(rows).sort_values("region")
```

## Lỗi thường gặp

- Phá thế hòa bằng phương thức đứng cuối bảng chữ cái
- Báo cáo mean rating thay vì median

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
