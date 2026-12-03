## Hướng làm

1. Tính n, mean và sd mẫu của `amount`.
2. se = sd / √n đo mức dao động của mean giữa các lần lấy mẫu.
3. Khoảng 95% là mean ± 1.96 × se; chỉ làm tròn ở bước cuối.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount"]
    n, mean, sd = len(a), a.mean(), a.std()
    se = sd / np.sqrt(n)
    out = pd.DataFrame(
        {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
    )
    return out.round(2)
```

## Lỗi thường gặp

- Chia sd cho n thay vì √n -> khoảng tin cậy hẹp quá mức
- Dùng sd tổng thể (ddof=0) cho một mẫu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
