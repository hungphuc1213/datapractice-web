## Hướng làm

1. Đếm người dùng và số chuyển đổi theo biến thể bằng `groupby('variant')['converted'].agg(['count', 'sum'])`.
2. Theo H0 hai biến thể có chung một tỷ lệ, nên z-test dùng tỷ lệ gộp trong sai số chuẩn.
3. Uplift tương đối chia cho tỷ lệ của nhóm đối chứng; so |z| với 1.96 cho mức 5%.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(ab_users):
    g = ab_users.groupby("variant")["converted"].agg(["count", "sum"])
    na, nb = g.loc["A", "count"], g.loc["B", "count"]
    pa, pb = g.loc["A", "sum"] / na, g.loc["B", "sum"] / nb
    pooled = (g.loc["A", "sum"] + g.loc["B", "sum"]) / (na + nb)
    z = (pb - pa) / np.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    return pd.DataFrame(
        {
            "users_a": [int(na)],
            "users_b": [int(nb)],
            "cr_a": [round(pa, 4)],
            "cr_b": [round(pb, 4)],
            "uplift_pct": [round((pb / pa - 1) * 100, 2)],
            "z_stat": [round(z, 3)],
            "significant": ["yes" if abs(z) > 1.96 else "no"],
        }
    )
```

## Lỗi thường gặp

- Báo cáo chênh lệch điểm phần trăm (cr_b − cr_a) × 100 làm uplift
- Dùng sai số chuẩn không gộp √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B) thay vì sai số chuẩn gộp

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
