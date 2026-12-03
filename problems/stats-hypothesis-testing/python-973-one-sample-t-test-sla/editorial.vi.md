## Hướng làm

1. Sai số chuẩn = s / √n.
2. Câu hỏi là một phía (chỉ quan tâm vượt 30), nên so với 1.645, không phải 1.96.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"].agg(n="count", mean_min="mean", sd_min="std").reset_index()
    g["t_stat"] = (g["mean_min"] - 30) / (g["sd_min"] / np.sqrt(g["n"]))
    g["breach"] = np.where(g["t_stat"] > 1.645, "yes", "no")
    g["mean_min"] = g["mean_min"].round(2)
    g["t_stat"] = g["t_stat"].round(3)
    return g[["city", "n", "mean_min", "t_stat", "breach"]].sort_values("city")
```

## Lỗi thường gặp

- Chia cho s thay vì sai số chuẩn s / √n
- Dùng giá trị tới hạn hai phía 1.96 cho câu hỏi một phía

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
