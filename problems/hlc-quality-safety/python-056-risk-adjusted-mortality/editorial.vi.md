## Hướng làm

1. Nhân số bệnh nhân của từng nhóm nguy cơ với tỷ lệ tham chiếu rồi cộng theo bệnh viện.
2. So tỷ lệ thô và tỷ số của Central với North.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(results, reference):
    d = results.merge(reference, on="risk_group")
    d["expected"] = d["patients"] * d["expected_rate"]
    out = d.groupby("hospital")[["patients", "deaths", "expected"]].sum()
    ratio = out["deaths"] / out["expected"]
    out["crude_rate_pct"] = (out["deaths"] / out["patients"] * 100).round(2)
    out["oe_ratio"] = ratio.round(2)
    out["reading"] = np.select([out["expected"] < 5, ratio > 1.2, ratio < 0.8], ["Too few cases", "Higher than expected", "Lower than expected"], "As expected")
    out["expected"] = out["expected"].round(2)
    return out.reset_index()[["hospital", "patients", "deaths", "crude_rate_pct", "expected", "oe_ratio", "reading"]].sort_values("hospital")
```

## Lỗi thường gặp

- Dự kiến cùng một tỷ lệ cho mọi bệnh nhân, nhẹ hay nặng
- Đánh giá cả bệnh viện chỉ có một hai ca dự kiến

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
