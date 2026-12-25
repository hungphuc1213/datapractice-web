## Hướng làm

1. Gộp theo SKU trước rồi sắp xếp: thứ tự quyết định kết quả `cumsum`.
2. Tỷ trọng trước sản phẩm = tỷ trọng cộng dồn − tỷ trọng của chính nó.
3. Có thể lồng `np.where` để chia ba nhóm.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(sales):
    g = sales.groupby("sku", as_index=False)["revenue"].sum()
    g = g.sort_values(["revenue", "sku"], ascending=[False, True]).reset_index(drop=True)
    share = g["revenue"] / g["revenue"].sum() * 100
    cum = share.cumsum()
    key = cum - share
    g["cum_share_pct"] = cum.round(2)
    g["abc_class"] = np.where(key < 80, "A", np.where(key < 95, "B", "C"))
    return g
```

## Lỗi thường gặp

- Phân nhóm bằng tỷ trọng cộng dồn đã tính cả chính sản phẩm đó
- So tỷ trọng riêng của sản phẩm với các mốc thay vì tỷ trọng cộng dồn

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
