## Hướng làm

1. Làm các bước theo thứ tự trên một DataFrame: loại trùng trước (nếu không các bản sao làm phình mọi con số), rồi làm sạch thành phố và trạng thái, rồi đọc giá.
2. Lọc lượt đặt hoàn thành và bỏ các dòng không có giá hợp lệ.
3. Tổng hợp bằng named aggregation: `groupby("city", as_index=False).agg(completed_jobs=("booking_id", "count"), revenue_usd=("price_usd", "sum"))`, làm tròn và sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(bookings):
    biz = ['customer_name', 'phone', 'city', 'service_type', 'technician_id', 'booked_at', 'price_text', 'technician_rating', 'status']
    df = bookings.sort_values("booking_id").drop_duplicates(subset=biz, keep="first").copy()
    city_map = {"ho chi minh city": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City", "saigon": "Ho Chi Minh City",
                "ha noi": "Hanoi", "hanoi": "Hanoi", "da nang": "Da Nang", "danang": "Da Nang", "can tho": "Can Tho"}
    df["city"] = df["city"].str.strip().str.lower().map(city_map).fillna("Unknown")
    status_map = {"completed": "completed", "complete": "completed", "done": "completed",
                  "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled", "pending": "pending", "new": "pending"}
    df = df[df["status"].str.strip().str.lower().map(status_map) == "completed"]
    price = df["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    df["price_usd"] = pd.to_numeric(price, errors="coerce")
    df = df.dropna(subset=["price_usd"])
    out = df.groupby("city", as_index=False).agg(completed_jobs=("booking_id", "count"), revenue_usd=("price_usd", "sum"))
    out["revenue_usd"] = out["revenue_usd"].round(2)
    return out.sort_values(["revenue_usd", "city"], ascending=[False, True])
```

## Lỗi thường gặp

- Bỏ qua bước loại trùng → lượt gửi lại bị tính hai lần
- Lọc trạng thái gốc == 'Completed' → mất 'done', 'COMPLETE' và 'completed'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
