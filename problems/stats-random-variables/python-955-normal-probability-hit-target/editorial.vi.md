## Hướng làm

1. Ước lượng mean và SD theo cửa hàng, merge chỉ tiêu.
2. Chuẩn hóa: z = (chỉ tiêu − mean) / sd.
3. Phần đuôi trên của phân phối chuẩn tắc: 0.5 · erfc(z / √2).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


import math


def solve(daily_revenue, targets):
    g = daily_revenue.groupby("store")["revenue_m"].agg(mean_m="mean", sd_m="std").reset_index()
    out = g.merge(targets, on="store")
    z = (out["target_m"] - out["mean_m"]) / out["sd_m"]
    out["p_hit_target"] = [0.5 * math.erfc(v / math.sqrt(2)) for v in z]   # P(X > target)
    out["mean_m"] = out["mean_m"].round(2)
    out["sd_m"] = out["sd_m"].round(2)
    out["p_hit_target"] = out["p_hit_target"].round(3)
    return out[["store", "mean_m", "sd_m", "target_m", "p_hit_target"]].sort_values("store")
```

## Lỗi thường gặp

- Trả về P(X < chỉ tiêu) thay vì P(X > chỉ tiêu)
- Quên √2 trong erfc(z / √2)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
