## Hướng làm

1. Nhóm theo `store` và chọn cột `cups`.
2. `mean()` và `median()` cho hai thước đo đầu; `median()` đã tự lấy trung bình hai giá trị ở giữa.
3. `Series.mode()` trả về mọi giá trị phổ biến nhất theo thứ tự tăng dần, nên `.mode().min()` giữ giá trị nhỏ nhất khi bằng nhau.
4. Làm tròn mean, đưa khóa nhóm về thành cột và sắp theo store.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily_sales):
    g = daily_sales.groupby("store")["cups"]
    out = pd.DataFrame(
        {
            "mean_cups": g.mean().round(2),
            "median_cups": g.median(),
            "mode_cups": g.agg(lambda s: s.mode().min()),
        }
    ).reset_index()
    return out.sort_values("store")
```

## Lỗi thường gặp

- Lấy giá trị đầu tiên của `value_counts()` làm mode -> khi bằng nhau thì không phải giá trị nhỏ nhất
- Lấy phần tử ở vị trí n // 2 của dãy đã sắp -> sai trung vị khi số ngày chẵn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
