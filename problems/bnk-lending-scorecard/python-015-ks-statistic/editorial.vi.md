## Hướng làm

1. Chia nguyên cho ra nhóm: `score // 50 * 50`.
2. Mỗi đường chia cho tổng của riêng nó nên cả hai kết thúc ở 100%.
3. KS khoảng 40 trở lên thường là scorecard có ích, dưới 20 là yếu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(loans):
    d = loans.copy()
    d["band"] = d["score"] // 50 * 50
    g = d.groupby("band").agg(loans=("loan_id", "count"), bad=("is_bad", "sum")).reset_index().sort_values("band")
    g["good"] = g["loans"] - g["bad"]
    g["cum_bad_pct"] = g["bad"].cumsum() / g["bad"].sum() * 100
    g["cum_good_pct"] = g["good"].cumsum() / g["good"].sum() * 100
    g["gap"] = (g["cum_bad_pct"] - g["cum_good_pct"]).round(2)
    g["is_ks"] = np.where(g["gap"] == g["gap"].max(), "yes", "no")
    g[["cum_bad_pct", "cum_good_pct"]] = g[["cum_bad_pct", "cum_good_pct"]].round(2)
    return g[["band", "loans", "bad", "cum_bad_pct", "cum_good_pct", "gap", "is_ks"]]
```

## Lỗi thường gặp

- Chia cả hai đường cho tổng số khoản vay
- Làm tròn đến bội 50 gần nhất thay vì làm tròn xuống

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
