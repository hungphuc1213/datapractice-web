## Hướng làm

1. Tổng hợp doanh thu theo ngày (chỉ ngày có dữ liệu, đúng yêu cầu).
2. `shift(1)` dời giá trị xuống một dòng để mỗi dòng thấy dòng trước; `diff()` = giá trị - giá trị trước, `pct_change()` = giá trị / giá trị trước - 1.
3. Làm tròn từng cột theo yêu cầu và định dạng ngày.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    rev = charging_sessions.groupby(charging_sessions["start_time"].dt.normalize())["cost_usd"].sum()
    out = pd.DataFrame({"revenue": rev, "prev_revenue": rev.shift(1), "change": rev.diff(), "change_pct": rev.pct_change() * 100})
    out[["revenue", "prev_revenue", "change"]] = out[["revenue", "prev_revenue", "change"]].round(2)
    out["change_pct"] = out["change_pct"].round(1)
    out = out.reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "revenue", "prev_revenue", "change", "change_pct"]]
```

## Lỗi thường gặp

- shift(-1) → so với ngày KẾ TIẾP
- Quên * 100 cho pct_change

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
