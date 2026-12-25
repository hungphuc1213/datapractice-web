## Hướng giải

1. Tỷ lệ phải tính lại từ thành phần, không được lấy trung bình.
2. UNION ALL thêm dòng Total từ tổng sessions và tổng orders.
3. Traffic dịch sang mobile là nơi conversion thấp hơn: đây là mix effect (nghịch lý Simpson).

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
So sánh conversion trước và sau theo từng thiết bị, thêm một dòng Total.
Dòng Total bằng tổng orders chia tổng sessions, không lấy trung bình tỷ lệ của các thiết bị.
```

## Query tham khảo

```sql
WITH s AS (
    SELECT device, period, SUM(sessions) AS sessions, SUM(orders) AS orders FROM funnel GROUP BY device, period
    UNION ALL
    SELECT 'Total', period, SUM(sessions), SUM(orders) FROM funnel GROUP BY period
),
r AS (
    SELECT device,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a
    FROM s
    GROUP BY device
)
SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(a - b, 2) AS change_pp
FROM r
ORDER BY (device = 'Total'), device;
```

## Lỗi thường gặp

- lấy trung bình hai tỷ lệ theo thiết bị để làm dòng Total
- đảo trước và sau khi tính thay đổi

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
