## Hướng làm

1. Dùng vòng lặp ở đây là hợp lý: tồn hôm nay phụ thuộc hôm qua.
2. Giữ các đơn đang về trong dictionary {ngày về: số lượng}.
3. Tính tay thử một sản phẩm trong năm ngày trước khi tin kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(demand, policy):
    rows = []
    for p in policy.itertuples():
        d = demand[demand["sku"] == p.sku].sort_values("day_no")
        stock, coming, orders, lost, out, closing = p.opening_stock, {}, 0, 0, 0, []
        for x in d.itertuples():
            stock += coming.pop(x.day_no, 0)
            sold = min(stock, x.units)
            stock -= sold
            if x.units > sold:
                out += 1
                lost += x.units - sold
            if stock + sum(coming.values()) <= p.reorder_point:
                orders += 1
                coming[x.day_no + p.lead_time_days] = coming.get(x.day_no + p.lead_time_days, 0) + p.order_quantity
            closing.append(stock)
        rows.append((p.sku, orders, out, lost, round((1 - lost / d["units"].sum()) * 100, 2), round(sum(closing) / len(closing), 1)))
    return pd.DataFrame(rows, columns=["sku", "orders", "stockout_days", "lost_units", "fill_rate_pct", "average_stock"]).sort_values("sku")
```

## Lỗi thường gặp

- Chỉ nhìn kệ hàng nên tối nào cũng đặt thêm
- Nhận hàng ngay sáng hôm sau, bất kể lead time

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
