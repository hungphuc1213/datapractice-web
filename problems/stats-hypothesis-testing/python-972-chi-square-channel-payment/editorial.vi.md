## Hướng làm

1. `pd.crosstab` dựng bảng quan sát.
2. `np.outer(tổng_dòng, tổng_cột) / n` cho mọi số đếm kỳ vọng cùng lúc.
3. Cộng (O − E)² / E trên mọi ô; so với giá trị tới hạn của df = (r − 1)(c − 1).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


def solve(orders):
    obs = pd.crosstab(orders["channel"], orders["payment"])
    n = obs.values.sum()
    exp = np.outer(obs.sum(axis=1), obs.sum(axis=0)) / n
    chi2 = float(((obs.values - exp) ** 2 / exp).sum())
    df = (obs.shape[0] - 1) * (obs.shape[1] - 1)
    crit = CRITICAL[df]
    return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
```

## Lỗi thường gặp

- Dùng cùng một số kỳ vọng cho mọi ô (tổng chung / số ô)
- Lấy df = số ô − 1 (và giá trị tới hạn của df đó)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
