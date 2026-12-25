## Hướng làm

1. Đổi phần trăm sang số thập phân trước.
2. `np.ceil` làm tròn lên, `np.maximum` đặt mức tối thiểu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(plans):
    d = plans.copy()
    p, e = d["base_rate_pct"] / 100, d["min_effect_points"] / 100
    n = np.ceil((16 * p * (1 - p) / e**2).round(6))
    d["visitors_per_group"] = n.astype(int)
    d["days_needed"] = np.maximum(np.ceil(2 * n / d["visitors_per_day"]), 14).astype(int)
    d["feasible"] = np.where(d["days_needed"] <= 42, "yes", "no")
    return d.sort_values("experiment")[["experiment", "visitors_per_group", "days_needed", "feasible"]]
```

## Lỗi thường gặp

- Chỉ tính đủ người cho một trong hai nhóm
- Cho phép thử nghiệm vài ngày, bỏ lỡ cuối tuần

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
