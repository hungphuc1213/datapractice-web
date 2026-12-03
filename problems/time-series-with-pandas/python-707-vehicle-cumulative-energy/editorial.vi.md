## Hướng làm

1. Sắp xếp trước: phép cộng dồn đi theo thứ tự dòng hiện tại.
2. `groupby(...).cumcount()` đánh số dòng trong mỗi nhóm bắt đầu từ 0, nên cộng 1.
3. `groupby(...)[cột].cumsum()` bắt đầu lại tổng cộng dồn cho mỗi xe.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    d["visit_no"] = d.groupby("vehicle_id").cumcount() + 1
    d["cumulative_kwh"] = d.groupby("vehicle_id")["energy_kwh"].cumsum().round(2)
    return d[["session_id", "vehicle_id", "visit_no", "cumulative_kwh"]]
```

## Lỗi thường gặp

- cumsum không groupby → tổng tiếp tục cộng qua các xe
- cumcount bắt đầu từ 0 → visit_no lệch một

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
