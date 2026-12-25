## Hướng làm

1. `pivot_table` chuyển các loại biến động thành cột.
2. `cumsum` cộng dồn số dư qua các tháng.
3. Thay phần mất bằng 0 thành NaN trước khi chia.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(movements, opening):
    t = movements.pivot_table(index="month", columns="type", values="amount", aggfunc="sum")
    t = t.reindex(columns=["new", "reactivation", "expansion", "contraction", "churn"]).fillna(0).sort_index()
    gain = t["new"] + t["reactivation"] + t["expansion"]
    loss = t["contraction"] + t["churn"]
    closing = opening["mrr"].iloc[0] + (gain - loss).cumsum()
    start = closing - (gain - loss)
    out = pd.DataFrame({"opening_mrr": start, "gained": gain, "lost": loss, "closing_mrr": closing})
    out["growth_pct"] = ((closing / start - 1) * 100).round(1)
    out["quick_ratio"] = (gain / loss.where(loss > 0)).round(2)
    return out.reset_index()
```

## Lỗi thường gặp

- Tháng không có contraction thành NaN thay vì 0
- Bỏ quên khách hạ gói

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
