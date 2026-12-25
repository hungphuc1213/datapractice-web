## Hướng làm

1. Sắp xếp trước rồi dùng vòng lặp: giờ sau phụ thuộc giờ trước.
2. `min` bảo đảm không khám quá số người đang có, và thời gian rảnh không thể để dành.
3. Đưa hàng đợi về 0 khi sang ngày mới.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(hours):
    d = hours.sort_values(["visit_date", "hour"]).reset_index(drop=True)
    d["capacity"] = d["doctors"] * 4
    waiting, treated = [], []
    queue, today = 0, None
    for row in d.itertuples():
        if row.visit_date != today:
            queue, today = 0, row.visit_date
        seen = min(queue + row.arrivals, row.capacity)
        queue = queue + row.arrivals - seen
        treated.append(seen)
        waiting.append(queue)
    d["treated"] = treated
    d["waiting_end"] = waiting
    d["wait_estimate_min"] = (d["waiting_end"] / d["capacity"] * 60).round(0)
    return d[["visit_date", "hour", "arrivals", "capacity", "treated", "waiting_end", "wait_estimate_min"]]
```

## Lỗi thường gặp

- Xét riêng từng giờ: hàng đợi của giờ trước biến mất
- Để phần rảnh buổi sáng sớm trừ vào hàng đợi về sau
- Mang hàng đợi sang sáng hôm sau

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
