## Hướng làm

1. Lặp qua `groupby('channel')` (hoặc dùng `apply`).
2. `Series.corr` mặc định tính hệ số Pearson r.
3. Bình phương r chưa làm tròn để ra r², làm tròn cả hai rồi sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(weekly_marketing):
    rows = []
    for channel, g in weekly_marketing.groupby("channel"):
        r = g["ad_spend"].corr(g["revenue"])
        rows.append({"channel": channel, "weeks": len(g), "pearson_r": round(r, 4), "r_squared": round(r**2, 4)})
    return pd.DataFrame(rows).sort_values("pearson_r", ascending=False)
```

## Lỗi thường gặp

- Dùng tương quan hạng Spearman thay vì Pearson
- Tính một hệ số tương quan trên mọi kênh gộp lại rồi lặp lại cho từng kênh

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
