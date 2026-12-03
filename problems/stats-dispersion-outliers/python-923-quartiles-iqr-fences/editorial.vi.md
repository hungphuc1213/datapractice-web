## Hướng làm

1. Duyệt từng nhóm thành phố (hoặc dùng `groupby().quantile`).
2. `Series.quantile(0.25)` / `(0.75)` cho Q1 và Q3.
3. Hàng rào = Q1 − 1.5 IQR và Q3 + 1.5 IQR; so sánh bằng `<` / `>` chặt.
4. Chỉ làm tròn khi ghi dòng kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    rows = []
    for city, s in deliveries.groupby("city")["minutes"]:
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                     "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                     "outliers": int(((s < lo) | (s > hi)).sum())})
    return pd.DataFrame(rows).sort_values("city")
```

## Lỗi thường gặp

- Dùng 3 × IQR (hàng rào outlier cực đoan) thay vì 1.5 × IQR
- Lấy tứ phân vị với interpolation='lower' (một giá trị có trong dữ liệu) thay vì mặc định

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
