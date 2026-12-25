## Hướng làm

1. Tính tổn thất từng ca rồi cộng lại.
2. `idxmax(axis=1)` trả về cột có giá trị lớn nhất.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(shifts):
    s = shifts.copy()
    s["possible"] = s["planned_min"] / s["ideal_cycle_min"]
    s["down"] = (s["planned_min"] - s["run_min"]) / s["ideal_cycle_min"]
    s["speed"] = s["run_min"] / s["ideal_cycle_min"] - s["total_units"]
    s["quality"] = s["total_units"] - s["good_units"]
    g = s.groupby("line")[["possible", "down", "speed", "quality", "good_units"]].sum()
    g["oee_pct"] = (g["good_units"] / g["possible"] * 100).round(1)
    g["biggest_loss"] = g[["down", "speed", "quality"]].idxmax(axis=1).map({"down": "Downtime", "speed": "Speed", "quality": "Quality"})
    g = g.rename(columns={"down": "lost_downtime", "speed": "lost_speed", "quality": "lost_quality"}).round({"possible": 0, "lost_downtime": 0, "lost_speed": 0})
    return g.reset_index().sort_values("line")[["line", "possible", "lost_downtime", "lost_speed", "lost_quality", "oee_pct", "biggest_loss"]]
```

## Lỗi thường gặp

- Coi số phút mất là số sản phẩm mất, bất kể cycle time
- So sản lượng với thời gian kế hoạch nên dừng máy bị tính hai lần

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
