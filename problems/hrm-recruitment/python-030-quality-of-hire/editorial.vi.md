## Hướng làm

1. Tính ngày mỗi người làm tròn sáu tháng.
2. Hai cột boolean, rồi cộng theo nguồn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(hires, source_cost):
    report = pd.Timestamp("2026-06-30")
    h = hires.copy()
    six = h["start_date"] + pd.DateOffset(months=6)
    h["judged"] = six <= report
    h["stayed"] = h["judged"] & (h["leave_date"].isna() | (h["leave_date"] >= six))
    g = h.groupby("source").agg(hires=("employee_id", "size"), judged=("judged", "sum"), stayed=("stayed", "sum"))
    out = source_cost.set_index("source").join(g)
    out["stay_rate_pct"] = (out["stayed"] / out["judged"].replace(0, np.nan) * 100).round(1)
    out["cost_per_hire"] = (out["cost"] / out["hires"]).round(0)
    return out.reset_index().sort_values("source")[["source", "hires", "judged", "stayed", "stay_rate_pct", "cost_per_hire"]]
```

## Lỗi thường gặp

- Đánh giá cả người mới: họ bị tính là không đạt
- Hỏi ai còn làm hôm nay: người nghỉ sau 9 tháng bị tính là không đạt

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
