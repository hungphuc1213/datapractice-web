## Hướng làm

1. Chia cho số vị trí trước.
2. Sắp xếp và `drop_duplicates("line")` để giữ trạm chậm nhất.
3. Takt đến từ khách, cycle time đến từ trạm.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(stations, demand):
    s = stations.copy()
    s["effective"] = s["cycle_s"] / s["workplaces"]
    b = s.sort_values(["effective", "station"], ascending=[False, True]).drop_duplicates("line").set_index("line")
    d = demand.set_index("line")
    sec = d["available_min"] * 60
    d["takt_s"] = (sec / d["units_per_day"]).round(1)
    d["bottleneck"] = b["station"]
    d["capacity"] = np.floor((sec / b["effective"]).round(6)).astype(int)
    d["missing_units"] = (d["units_per_day"] - d["capacity"]).clip(lower=0)
    return d.reset_index().sort_values("line")[["line", "takt_s", "bottleneck", "capacity", "missing_units"]]
```

## Lỗi thường gặp

- Bỏ qua vị trí song song nên đổ lỗi nhầm trạm
- Tính công suất bằng trung bình các trạm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
