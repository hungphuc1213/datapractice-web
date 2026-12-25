## Hướng làm

1. Nhập cộng dồn (cũ nhất trước) − số đã bán = số còn lại tính đến lô này.
2. Chặn số đó trong khoảng từ 0 đến số lượng của lô.
3. Chia số còn lại vào các nhóm tuổi rồi cộng theo sản phẩm.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(receipts, sales):
    r = receipts.sort_values(["sku", "received_date"], ascending=[True, True]).merge(sales, on="sku")
    r["cum"] = r.groupby("sku")["units"].cumsum()
    r["left"] = (r["cum"] - r["units_sold"]).clip(lower=0)
    r["left"] = np.minimum(r["left"], r["units"])
    age = (pd.Timestamp("2026-06-30") - r["received_date"]).dt.days
    r["d0"] = r["left"].where(age <= 60, 0)
    r["d61"] = r["left"].where((age > 60) & (age <= 120), 0)
    r["d121"] = r["left"].where(age > 120, 0)
    g = r.groupby("sku")[["left", "d0", "d61", "d121"]].sum()
    g.columns = ["stock_units", "age_0_60", "age_61_120", "age_over_120"]
    g["old_stock_pct"] = (g["age_over_120"] / g["stock_units"].replace(0, np.nan) * 100).round(2)
    return g.reset_index().sort_values("sku")
```

## Lỗi thường gặp

- Trừ lô mới nhất trước (LIFO)
- Tính tuổi mọi thứ đã nhập, dù đã bán hay chưa

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
