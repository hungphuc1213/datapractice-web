## Hướng làm

1. Đổi biên lãi thành tiền trước.
2. `np.where` ghi quyết định.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(campaigns):
    d = campaigns.copy()
    d["roas"] = (d["revenue"] / d["spend"]).round(2)
    d["break_even_roas"] = (100 / d["margin_pct"]).round(2)
    d["profit"] = (d["revenue"] * d["margin_pct"] / 100 - d["spend"]).round(0)
    d["decision"] = np.where(d["profit"] > 0, "Scale", "Fix or stop")
    return d.sort_values("profit", ascending=False)[["campaign", "roas", "break_even_roas", "profit", "decision"]]
```

## Lỗi thường gặp

- Lấy doanh thu trừ chi phí quảng cáo, quên giá vốn
- Dùng mốc ROAS bằng 3 cho mọi sản phẩm, bất kể biên lãi

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
