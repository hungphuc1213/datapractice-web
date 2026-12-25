## Hướng làm

1. Pivot về mỗi thử nghiệm một dòng.
2. Khoảng chứa số 0 thì chưa chứng minh được gì theo cả hai chiều.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(results):
    p = results.pivot(index="experiment", columns="variant", values=["visitors", "buyers"])
    na, nb = p["visitors"]["A"], p["visitors"]["B"]
    ra, rb = p["buyers"]["A"] / na, p["buyers"]["B"] / nb
    se = np.sqrt(ra * (1 - ra) / na + rb * (1 - rb) / nb)
    d = rb - ra
    out = pd.DataFrame({"diff_points": d * 100, "low": (d - 1.96 * se) * 100, "high": (d + 1.96 * se) * 100})
    out["verdict"] = np.select([out["low"] > 0, out["high"] < 0], ["B better", "B worse"], "Not proven")
    return out.round(2).reset_index().sort_values("experiment")
```

## Lỗi thường gặp

- Tuyên bố người thắng chỉ dựa vào dấu của chênh lệch
- Chỉ dùng một sai số chuẩn: độ tin cậy 68%

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
