## Hướng làm

1. `groupby('product')['units']` rồi `max() - min()`.
2. `std(ddof=1)` chia cho n − 1: dùng cho dữ liệu mẫu.
3. Khi ít quan sát, hai SD khác nhau rõ; khi có hàng nghìn quan sát thì gần như bằng nhau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily_units):
    g = daily_units.groupby("product")["units"]
    out = pd.DataFrame({
        "range_units": g.max() - g.min(),
        "sample_sd": g.std(ddof=1).round(2),
        "population_sd": g.std(ddof=0).round(2),
    }).reset_index()
    return out.sort_values("product")
```

## Lỗi thường gặp

- Dùng ddof=0 cho cả SD mẫu
- Tính range bằng max − mean

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
