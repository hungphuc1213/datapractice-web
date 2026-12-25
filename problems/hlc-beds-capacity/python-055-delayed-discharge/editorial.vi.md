## Hướng làm

1. Trừ hai ngày rồi giữ các dòng lớn hơn 0.
2. Tổng số ngày và số bệnh nhân trả lời hai câu hỏi khác nhau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(discharges):
    d = discharges.copy()
    d["days"] = (d["left_on"] - d["ready_on"]).dt.days
    late = d[d["days"] > 0]
    out = late.groupby("reason").agg(patients=("stay_id", "size"), blocked_days=("days", "sum"), avg_delay=("days", "mean")).reset_index()
    out["avg_delay"] = out["avg_delay"].round(1)
    out = out.sort_values(["blocked_days", "reason"], ascending=[False, True])
    out["share_pct"] = (out["blocked_days"] / out["blocked_days"].sum() * 100).round(1)
    out["beds_blocked"] = (out["blocked_days"] / 30).round(2)
    return out
```

## Lỗi thường gặp

- Xếp hạng theo số bệnh nhân thay vì số ngày
- Chia độ trễ cho mọi bệnh nhân

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
