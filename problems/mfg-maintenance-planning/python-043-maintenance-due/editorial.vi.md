## Hướng làm

1. Lọc loại công việc rồi lấy ngày gần nhất của mỗi máy.
2. Đổi ngày sang giờ chạy trước khi so sánh.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(machines, jobs):
    today = pd.Timestamp("2026-06-30")
    last = jobs[jobs["kind"] == "service"].groupby("machine")["job_date"].max()
    d = machines.copy()
    d["last_service"] = d["machine"].map(last)
    d["hours_since"] = (today - d["last_service"]).dt.days * d["hours_per_day"]
    d["used_pct"] = (d["hours_since"] / d["interval_hours"] * 100).round(1)
    d["status"] = np.select([d["hours_since"] >= d["interval_hours"], d["hours_since"] >= 0.8 * d["interval_hours"]], ["Overdue", "Plan now"], "OK")
    return d.sort_values(["used_pct", "machine"], ascending=[False, True])[["machine", "last_service", "hours_since", "used_pct", "status"]]
```

## Lỗi thường gặp

- Để lần sửa chữa đặt lại bộ đếm nên máy quá hạn trông vẫn ổn
- So số ngày với chu kỳ tính bằng giờ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
