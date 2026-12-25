## Hướng làm

1. `drop_duplicates()` cho một dòng mỗi cặp đơn, sản phẩm.
2. Merge bảng với chính nó theo `order_id` rồi giữ `product_a` < `product_b`.
3. Lift so tỷ trọng thật của cặp với tỷ trọng kỳ vọng nếu hai sản phẩm độc lập với nhau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(order_items):
    items = order_items.drop_duplicates()
    n = items["order_id"].nunique()
    orders = items.groupby("product")["order_id"].nunique()
    pairs = items.merge(items, on="order_id", suffixes=("_a", "_b"))
    pairs = pairs[pairs["product_a"] < pairs["product_b"]]
    out = pairs.groupby(["product_a", "product_b"]).size().reset_index(name="orders_together")
    out = out[out["orders_together"] >= 3]
    p_ab = out["orders_together"] / n
    a = out["product_a"].map(orders)
    b = out["product_b"].map(orders)
    out["confidence_pct"] = (out["orders_together"] / a * 100).round(2)
    out["lift"] = (p_ab / ((a / n) * (b / n))).round(3)
    return out.sort_values(["lift", "product_a", "product_b"], ascending=[False, True, True])
```

## Lỗi thường gặp

- Giữ dòng trùng nên một đơn bị đếm thành nhiều cặp
- Chỉ chia cho P(a): đó là confidence, không phải lift

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
