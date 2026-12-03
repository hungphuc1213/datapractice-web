## Hướng làm

1. `quantile([0.25, 0.75])` trả về cả hai tứ phân vị cùng lúc.
2. Hàng rào là Q1 - 1.5·IQR và Q3 + 1.5·IQR; quy tắc IQR vững vì tứ phân vị không bị giá trị cực đoan kéo lệch (khác với trung bình và std).
3. Lọc cả hai phía và gắn nhãn bằng `np.where`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    q1, q3 = orders["amount_usd"].quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = orders[(orders["amount_usd"] < low) | (orders["amount_usd"] > high)].copy()
    out["side"] = np.where(out["amount_usd"] > high, "high", "low")
    return out.sort_values("amount_usd", ascending=False)[["order_id", "customer_id", "amount_usd", "side"]]
```

## Lỗi thường gặp

- Dùng hàng rào 3 x IQR (chỉ ngoại lai cực đoan) thay vì 1.5 x IQR
- Dùng trung bình ± 1.5 std thay vì hàng rào IQR

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
