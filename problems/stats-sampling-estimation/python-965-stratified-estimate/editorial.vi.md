## Hướng làm

1. Mean theo từng thành phố (tầng), merge tỷ trọng tổng thể.
2. Đặt trọng số mean của mỗi tầng theo tỷ trọng trong tổng thể, không phải trong mẫu.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(responses, city_share):
    means = responses.groupby("city", as_index=False)["spend_k"].mean()
    m = means.merge(city_share, on="city")
    stratified = (m["spend_k"] * m["population_share"]).sum()
    simple = responses["spend_k"].mean()
    return pd.DataFrame([{
        "simple_mean": round(simple, 2),
        "stratified_mean": round(stratified, 2),
        "difference": round(simple - stratified, 2),
    }])
```

## Lỗi thường gặp

- Lấy trung bình các mean thành phố với trọng số bằng nhau
- Đặt trọng số theo số câu trả lời (chính là mean đơn giản)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
