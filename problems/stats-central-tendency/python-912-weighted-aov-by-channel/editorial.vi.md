## Hướng làm

1. Doanh thu một tháng = `orders × aov`; thêm thành một cột.
2. Nhóm theo kênh: trung bình `aov`, tổng doanh thu, tổng số đơn.
3. AOV có trọng số = tổng doanh thu / tổng số đơn, nên tháng đông đơn nặng ký hơn tháng vắng.
4. Làm tròn cả hai giá trị trung bình và sắp `weighted_aov` giảm dần.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(channel_months):
    df = channel_months.assign(revenue=channel_months["orders"] * channel_months["aov"])
    g = df.groupby("channel", as_index=False).agg(
        simple_avg_aov=("aov", "mean"), revenue=("revenue", "sum"), orders=("orders", "sum")
    )
    g["weighted_aov"] = g["revenue"] / g["orders"]
    out = g[["channel", "simple_avg_aov", "weighted_aov"]].round(2)
    return out.sort_values("weighted_aov", ascending=False)
```

## Lỗi thường gặp

- Dùng trung bình cộng AOV các tháng làm AOV có trọng số -> tháng ít đơn được tính nặng ngang tháng nhiều đơn
- Chia tổng doanh thu cho số tháng thay vì cho tổng số đơn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
