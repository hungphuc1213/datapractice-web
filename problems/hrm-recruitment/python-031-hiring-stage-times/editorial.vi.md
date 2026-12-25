## Hướng làm

1. Pivot về mỗi hồ sơ một dòng, mỗi giai đoạn một cột.
2. Trừ các cột kề nhau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(stage_log):
    order = ["Applied", "Screened", "Interviewed", "Offered", "Accepted"]
    w = stage_log.pivot(index="application_id", columns="stage", values="reached_on").reindex(columns=order)
    rows = []
    for a, b in zip(order, order[1:]):
        days = (w[b] - w[a]).dt.days.dropna()
        rows.append((f"{a} → {b}", len(days), round(len(days) / w[a].notna().sum() * 100, 1), float(days.median()), int((days > 14).sum())))
    return pd.DataFrame(rows, columns=["step", "candidates", "pass_rate_pct", "median_days", "over_14_days"])
```

## Lỗi thường gặp

- Chia cho toàn bộ hồ sơ nên bước sau trông rất tệ
- Dùng trung bình: vài ứng viên bị bỏ quên chi phối kết quả

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
