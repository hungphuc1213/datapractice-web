## Hướng làm

1. P(mua | khuyến mãi): giữ các dòng saw_promo = 1, rồi lấy mean của purchased.
2. Độc lập nghĩa là lift ≈ 1; lift 1.6 nghĩa là người thấy khuyến mãi mua nhiều hơn 60% (tương quan, chưa chứng minh nhân quả).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(visits):
    rows = []
    for ch, g in visits.groupby("channel"):
        p_buy = g["purchased"].mean()
        p_buy_promo = g.loc[g["saw_promo"] == 1, "purchased"].mean()
        lift = p_buy_promo / p_buy
        rows.append({"channel": ch, "p_buy": round(p_buy, 3), "p_buy_given_promo": round(p_buy_promo, 3),
                     "lift": round(lift, 2), "independent": "yes" if abs(lift - 1) < 0.1 else "no"})
    return pd.DataFrame(rows).sort_values("channel")
```

## Lỗi thường gặp

- Tính P(khuyến mãi | mua) thay vì P(mua | khuyến mãi)
- Dùng xác suất đồng thời P(khuyến mãi và mua) thay vì xác suất có điều kiện

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
