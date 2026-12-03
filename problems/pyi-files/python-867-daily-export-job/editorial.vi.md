## Hướng làm

1. Hai vòng lặp: trang, rồi đơn.
2. Cộng dồn `(số_đơn, doanh_thu)` theo ngày.
3. Ghi tiêu đề, rồi các ngày đã sắp xếp.

## Lời giải mẫu

```python
import json


def daily_csv(pages_json):
    totals = {}
    for page in json.loads(pages_json):
        for o in page["orders"]:
            if o["status"] != "delivered":
                continue
            day = o["created_at"][:10]
            count, revenue = totals.get(day, (0, 0))
            totals[day] = (count + 1, revenue + o["amount"])
    lines = ["date,orders,revenue"]
    for day in sorted(totals):
        lines.append(f"{day},{totals[day][0]},{totals[day][1]}")
    return lines
```

## Lỗi thường gặp

- chỉ đọc trang đầu
- tính cả đơn đã hủy

## Tự làm lại

Đóng tab này, tự viết lại hàm `daily_csv` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
