## Hướng làm

1. SRM là kiểm định chi-square độ phù hợp so với 50/50.
2. Chênh 0,7 điểm là nhiễu với 4.000 người dùng nhưng là lỗi thật với 40.000 người.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(experiments):
    out = experiments.copy()
    e = (out["users_a"] + out["users_b"]) / 2
    chi2 = (out["users_a"] - e) ** 2 / e + (out["users_b"] - e) ** 2 / e
    out["share_a_pct"] = (out["users_a"] / (out["users_a"] + out["users_b"]) * 100).round(2)
    out["chi2"] = chi2.round(3)
    out["srm"] = np.where(chi2 > 3.841, "yes", "no")
    return out.sort_values("experiment")
```

## Lỗi thường gặp

- Chia cho số quan sát thay vì số kỳ vọng
- Gắn cờ SRM khi tỷ trọng lệch hơn 1 điểm phần trăm, bất kể cỡ mẫu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
