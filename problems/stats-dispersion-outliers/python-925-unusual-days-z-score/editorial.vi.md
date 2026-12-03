## Hướng làm

1. `groupby('store')['revenue_m'].transform('mean')` đưa mean của cửa hàng lên từng dòng; tương tự với `'std'`.
2. Lọc |z| > 2, rồi gắn nhãn hướng bằng `np.where`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily_revenue):
    df = daily_revenue.copy()
    g = df.groupby("store")["revenue_m"]
    df["z"] = (df["revenue_m"] - g.transform("mean")) / g.transform("std")
    out = df[df["z"].abs() > 2].copy()
    out["z"] = out["z"].round(2)
    out["direction"] = np.where(out["z"] > 0, "high", "low")
    return out[["store", "date", "revenue_m", "z", "direction"]].sort_values(["store", "date"])
```

## Lỗi thường gặp

- Dùng mean và SD của toàn bộ cửa hàng gộp lại
- Dùng |z| > 3 nên bỏ sót phần lớn ngày bất thường

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
