## Hướng làm

1. `dt.dayofweek` cho biết thứ trong tuần.
2. Tạo bảng baseline nhỏ theo cửa hàng và thứ, rồi merge vào các ngày khuyến mãi.
3. Chỉ làm tròn ở bước cuối.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily_sales):
    d = daily_sales.copy()
    d["dow"] = d["sale_date"].dt.dayofweek
    base = d[d["promo"] == "no"].groupby(["store", "dow"])["units"].mean().rename("base").reset_index()
    p = d[d["promo"] == "yes"].merge(base, on=["store", "dow"])
    g = p.groupby("store").agg(promo_units=("units", "sum"), baseline_units=("base", "sum"))
    g["incremental_units"] = g["promo_units"] - g["baseline_units"]
    g["uplift_pct"] = (g["incremental_units"] / g["baseline_units"] * 100).round(2)
    g[["baseline_units", "incremental_units"]] = g[["baseline_units", "incremental_units"]].round(1)
    return g.reset_index().sort_values("store")
```

## Lỗi thường gặp

- Dùng một trung bình cho mọi thứ nên hiệu ứng cuối tuần bị tính cho khuyến mãi
- Để ngày khuyến mãi lẫn trong baseline
- Chia cho số bán khi khuyến mãi

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
