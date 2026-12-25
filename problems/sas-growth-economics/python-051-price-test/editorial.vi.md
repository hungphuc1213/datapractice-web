## Hướng làm

1. Tính tỷ lệ mua, doanh thu mỗi khách và bình phương sai số cho từng dòng.
2. `pivot` đặt A và B cạnh nhau.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(price_tests):
    d = price_tests.copy()
    p = d["buyers"] / d["visitors"]
    d["rpv"] = p * d["price"]
    d["se2"] = d["price"] ** 2 * p * (1 - p) / d["visitors"]
    w = d.pivot(index="product", columns="variant", values=["price", "rpv", "se2"])
    diff = w["rpv"]["B"] - w["rpv"]["A"]
    se = (w["se2"]["A"] + w["se2"]["B"]) ** 0.5
    out = pd.DataFrame({"rpv_a": w["rpv"]["A"], "rpv_b": w["rpv"]["B"], "difference": diff, "low": diff - 1.96 * se, "high": diff + 1.96 * se})
    out["decision"] = np.select([out["low"] > 0, out["high"] < 0], ["Use the new price", "Keep the old price"], "Not clear yet")
    return out.round(3).reset_index().sort_values("product")
```

## Lỗi thường gặp

- Chọn con số cao hơn, bỏ qua độ bất định
- So conversion rate nên giá cao không bao giờ thắng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
