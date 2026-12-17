## Hướng giải

1. `ROWS` đếm theo dòng; `RANGE` với độ lệch INTERVAL so sánh **giá trị** của ORDER BY (ở đây là ngày).
2. `RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW` = mọi dòng có ngày trong 6 ngày trước đó, cộng hôm nay.
3. PARTITION BY kitchen để mỗi bếp có cửa sổ riêng.

## Query tham khảo

```sql
SELECT
    kitchen, day, boxes,
    SUM(boxes) OVER (
        PARTITION BY kitchen
        ORDER BY day
        RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
    ) AS boxes_7d
FROM daily_boxes
ORDER BY kitchen, day;
```

## Lỗi thường gặp

- ROWS 6 PRECEDING lấy 7 dòng gần nhất, có thể trải hơn 7 ngày
- INTERVAL '7 days' PRECEDING tạo cửa sổ 8 ngày
- thiếu PARTITION BY: cửa sổ trộn các bếp

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
