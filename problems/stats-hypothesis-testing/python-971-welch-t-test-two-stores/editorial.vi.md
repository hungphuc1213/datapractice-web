## Hướng làm

1. Tách `amount` theo cửa hàng.
2. `Series.var()` là phương sai mẫu; chia cho n để ra bình phương sai số chuẩn của từng nhóm.
3. t là chênh lệch mean chia cho sai số chuẩn gộp; df theo công thức Welch.
4. So |t| với 1.96 và làm tròn ở bước cuối.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.loc[orders["store"] == "A", "amount"]
    b = orders.loc[orders["store"] == "B", "amount"]
    va, vb = a.var() / len(a), b.var() / len(b)
    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    return pd.DataFrame(
        {
            "n_a": [len(a)],
            "n_b": [len(b)],
            "mean_a": [round(a.mean(), 2)],
            "mean_b": [round(b.mean(), 2)],
            "t_stat": [round(t, 3)],
            "df": [round(df, 1)],
            "significant": ["yes" if abs(t) > 1.96 else "no"],
        }
    )
```

## Lỗi thường gặp

- Dùng bậc tự do n_A + n_B − 2 (kiểm định Student) thay vì công thức Welch
- Dùng phương sai tổng thể (ddof=0) trong thống kê t

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
