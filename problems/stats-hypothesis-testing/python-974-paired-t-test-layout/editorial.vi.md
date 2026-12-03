## Hướng làm

1. Ghép cặp loại bỏ khác biệt về quy mô cửa hàng: làm việc trên d = sau − trước.
2. Kiểm định t cặp chính là kiểm định t một mẫu của d so với 0.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


T_CRIT = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
          16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093}


def solve(store_baskets):
    d = store_baskets["basket_after_k"] - store_baskets["basket_before_k"]
    n = len(d)
    t = d.mean() / (d.std() / np.sqrt(n))
    crit = T_CRIT[n - 1]
    return pd.DataFrame([{
        "mean_diff": round(d.mean(), 2),
        "t_stat": round(t, 3),
        "df": n - 1,
        "critical_value": crit,
        "significant": "yes" if abs(t) > crit else "no",
    }])
```

## Lỗi thường gặp

- Coi trước và sau là hai nhóm độc lập (Welch t) thay vì ghép cặp
- Dùng df = n thay vì n − 1

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
