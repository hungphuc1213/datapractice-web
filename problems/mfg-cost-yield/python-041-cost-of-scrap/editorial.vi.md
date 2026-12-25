## Hướng làm

1. Sắp theo `step_no` rồi `cumsum`.
2. `map` với `value_counts` mang về số khung.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(stations, scrapped):
    s = stations.sort_values("step_no").copy()
    s["cost_per_frame"] = (s["material_cost"] + s["work_cost"]).cumsum()
    n = scrapped["station"].value_counts()
    s["frames"] = s["station"].map(n).fillna(0).astype(int)
    s["scrap_cost"] = s["frames"] * s["cost_per_frame"]
    s["cost_share_pct"] = (s["scrap_cost"] / s["scrap_cost"].sum() * 100).round(1)
    return s[["station", "frames", "cost_per_frame", "scrap_cost", "cost_share_pct"]]
```

## Lỗi thường gặp

- Chỉ tính chi phí do chính trạm đó thêm vào
- Quên phần công đã bỏ vào khung
- Cộng dồn theo thứ tự trong file, không theo quy trình

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
