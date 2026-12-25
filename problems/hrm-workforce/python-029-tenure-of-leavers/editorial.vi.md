## Hướng làm

1. `pd.DateOffset(months=6)` cộng tháng theo lịch.
2. `reindex` giữ lại nhóm trống.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(leavers):
    d = leavers[leavers["reason"] == "resigned"].copy()
    h = d["hire_date"]
    half, one, three = h + pd.DateOffset(months=6), h + pd.DateOffset(years=1), h + pd.DateOffset(years=3)
    labels = ["1. under 6 months", "2. 6 to 12 months", "3. 1 to 3 years", "4. 3 years and more"]
    d["tenure"] = np.select([d["leave_date"] < half, d["leave_date"] < one, d["leave_date"] < three], labels[:3], labels[3])
    n = d["tenure"].value_counts().reindex(labels, fill_value=0)
    return pd.DataFrame({"tenure": labels, "leavers": n.to_numpy(), "share_pct": (n / n.sum() * 100).round(1).to_numpy()})
```

## Lỗi thường gặp

- Trộn cả người bị cho nghỉ, vốn do công ty quyết định
- Đưa người nghỉ đúng 6 tháng hoặc 1 năm vào nhóm thấp hơn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
