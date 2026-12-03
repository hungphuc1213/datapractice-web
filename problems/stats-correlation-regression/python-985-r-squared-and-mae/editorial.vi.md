## Hướng làm

1. `np.polyfit(x, y, 1)` trả về [slope, intercept].
2. R² so sai số phần dư với sai số khi luôn dự báo bằng mean.
3. MAE có cùng đơn vị với metric: dễ giải thích cho bên kinh doanh.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(campaigns):
    rows = []
    for region, g in campaigns.groupby("region"):
        slope, intercept = np.polyfit(g["budget_m"], g["revenue_m"], 1)
        pred = intercept + slope * g["budget_m"]
        res = g["revenue_m"] - pred
        ss_res = (res ** 2).sum()
        ss_tot = ((g["revenue_m"] - g["revenue_m"].mean()) ** 2).sum()
        rows.append({"region": region, "slope": round(slope, 3), "intercept": round(intercept, 2),
                     "r_squared": round(1 - ss_res / ss_tot, 3), "mae": round(res.abs().mean(), 2)})
    return pd.DataFrame(rows).sort_values("region")
```

## Lỗi thường gặp

- Báo cáo Pearson r thay vì R²
- Báo cáo mean squared error thay cho MAE

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
