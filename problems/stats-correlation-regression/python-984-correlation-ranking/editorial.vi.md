## Hướng làm

1. `Series.corr` cho Pearson r.
2. Độ mạnh xét theo |r|; dấu chỉ cho biết chiều.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(weekly):
    rows = []
    for col in ["visits", "ad_spend_m", "discount_pct", "avg_rating"]:
        r = weekly[col].corr(weekly["revenue_m"])
        a = abs(r)
        rows.append({"metric": col, "r": round(r, 3),
                     "strength": "strong" if a >= 0.7 else "moderate" if a >= 0.4 else "weak",
                     "_abs": a})
    out = pd.DataFrame(rows).sort_values("_abs", ascending=False)
    return out[["metric", "r", "strength"]]
```

## Lỗi thường gặp

- Sắp xếp theo r thay vì |r|, nên tương quan âm mạnh bị xếp cuối
- Gắn nhãn độ mạnh theo r, nên tương quan âm luôn bị gọi là 'weak'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
