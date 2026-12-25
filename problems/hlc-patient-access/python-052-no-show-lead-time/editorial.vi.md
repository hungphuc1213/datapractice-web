## Hướng làm

1. `pd.cut` với các mốc −1, 1, 7, 14 bao gồm mốc bên phải.
2. Trung bình của True/False chính là tỷ lệ.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(appointments):
    d = appointments[appointments["status"] != "cancelled"].copy()
    d["lead"] = (d["visit_on"] - d["booked_on"]).dt.days
    d["lead_group"] = pd.cut(d["lead"], [-1, 1, 7, 14, 1000], labels=["1) 0-1 days", "2) 2-7 days", "3) 8-14 days", "4) over 14 days"]).astype(str)
    d["missed"] = d["status"] == "no_show"
    out = d.groupby("lead_group").agg(visits=("missed", "size"), no_show_pct=("missed", "mean")).reset_index()
    out["no_show_pct"] = (out["no_show_pct"] * 100).round(1)
    for name, flag in (("with_reminder_pct", "yes"), ("without_reminder_pct", "no")):
        part = d[d["reminder"] == flag].groupby("lead_group")["missed"].mean() * 100
        out[name] = out["lead_group"].map(part).round(1)
    return out.sort_values("lead_group")
```

## Lỗi thường gặp

- Xếp ngày thứ 7 và 14 sang nhóm sau
- Tính lịch đã hủy là lượt khám dự kiến

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
