## Hướng làm

1. `pd.cut(..., bins=[0, 100, …, 500, np.inf], right=False, labels=…)` đưa mỗi giá vào khoảng có chứa cận dưới.
2. `value_counts().reindex(LABELS, fill_value=0)` giữ đủ mọi khoảng theo thứ tự, kể cả khoảng rỗng.
3. Chia cho tổng số sản phẩm để ra tỷ trọng rồi làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


def solve(products):
    band = pd.cut(
        products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], right=False, labels=LABELS
    )
    counts = band.value_counts().reindex(LABELS, fill_value=0)
    out = pd.DataFrame({"price_band": LABELS, "products": counts.to_numpy()})
    out["share_pct"] = (out["products"] / len(products) * 100).round(2)
    return out
```

## Lỗi thường gặp

- Dùng `pd.cut` với mặc định `right=True` -> giá đúng bằng 100, 200… rơi vào khoảng bên dưới
- Bỏ mất các khoảng không có sản phẩm thay vì hiện với giá trị 0

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
