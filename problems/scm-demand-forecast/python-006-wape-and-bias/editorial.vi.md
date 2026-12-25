## Hướng làm

1. Xuất phát từ bảng dự báo bằng left merge và điền 0 cho lượng bán bị thiếu.
2. WAPE dùng sai số tuyệt đối, bias giữ nguyên dấu.
3. Dự báo chỉ có ích khi thắng được naive forecast.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(forecasts, actuals):
    d = forecasts.merge(actuals, on=["sku", "month"], how="left")
    d["units"] = d["units"].fillna(0)
    d["err"] = d["forecast"] - d["units"]
    d["abs_err"] = d["err"].abs()
    d["abs_naive"] = (d["naive_forecast"] - d["units"]).abs()
    g = d.groupby("sku")[["units", "err", "abs_err", "abs_naive"]].sum()
    out = pd.DataFrame({
        "wape_pct": (g["abs_err"] / g["units"] * 100).round(2),
        "bias_pct": (g["err"] / g["units"] * 100).round(2),
        "naive_wape_pct": (g["abs_naive"] / g["units"] * 100).round(2),
    })
    out["beats_naive"] = np.where(g["abs_err"] < g["abs_naive"], "yes", "no")
    return out.reset_index().sort_values("sku")
```

## Lỗi thường gặp

- Inner merge làm mất tháng không bán được, đúng nơi dự báo sai nhất
- Dùng sai số tuyệt đối cho bias nên mất chiều lệch
- Lấy trung bình phần trăm từng tháng (MAPE): tháng bán ít bị tính quá nặng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
