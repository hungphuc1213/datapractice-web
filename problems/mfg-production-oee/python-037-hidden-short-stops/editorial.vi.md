## Hướng làm

1. Sắp xếp rồi `diff` trong từng máy.
2. Sản phẩm đầu của mỗi máy không có gap.
3. `where` chỉ giữ thời gian mất ở các lần dừng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(unit_log):
    d = unit_log.sort_values(["machine", "finished_at"])
    gap = d.groupby("machine")["finished_at"].diff().dt.total_seconds()
    d["short"] = (gap > 120) & (gap <= 300)
    d["long"] = gap > 300
    d["short_s"] = (gap - 60).where(d["short"], 0)
    d["long_s"] = (gap - 60).where(d["long"], 0)
    g = d.groupby("machine").agg(units=("short", "size"), short_stops=("short", "sum"), short_min=("short_s", "sum"), long_stops=("long", "sum"), long_min=("long_s", "sum"))
    g[["short_min", "long_min"]] = (g[["short_min", "long_min"]] / 60).round(1)
    return g.reset_index().sort_values("machine")
```

## Lỗi thường gặp

- Tính gap mà không tách từng máy
- Tính cả chu kỳ bình thường là thời gian mất
- Coi gap đúng 120 giây là một lần dừng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
