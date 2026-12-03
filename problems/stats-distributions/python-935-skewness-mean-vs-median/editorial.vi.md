## Hướng làm

1. Đuôi dài bên phải kéo mean lên cao hơn median.
2. `np.select` gán nhãn cho hai điều kiện, kèm giá trị mặc định.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    g = orders.groupby("category")["amount_k"]
    out = pd.DataFrame({"mean_k": g.mean(), "median_k": g.median()}).reset_index()
    ratio = out["mean_k"] / out["median_k"]
    out["shape"] = np.select([ratio > 1.05, ratio < 0.95], ["right-skewed", "left-skewed"], default="symmetric")
    out["mean_k"] = out["mean_k"].round(1)
    out["median_k"] = out["median_k"].round(1)
    return out.sort_values("category")
```

## Lỗi thường gặp

- Đảo nhãn: mean > median bị gọi là lệch trái
- Dùng median / mean nên so sánh bị đảo

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
