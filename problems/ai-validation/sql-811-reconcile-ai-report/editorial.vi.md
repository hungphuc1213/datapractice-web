## Hướng giải

1. Đối chiếu phải nhìn từ cả hai phía: FULL JOIN giữ lại dòng không khớp của mỗi bên.
2. Trong CASE, xét trường hợp thiếu một bên trước.
3. Sau đó mới so chênh lệch với ngưỡng cho phép.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Đối chiếu doanh thu trong ai_report với bảng orders theo từng kênh.
Liệt kê cả những kênh chỉ có ở một bên: báo cáo thiếu, hoặc nguồn không có.
```

## Query tham khảo

```sql
WITH s AS (
    SELECT channel, SUM(amount) AS source_revenue
    FROM orders
    WHERE status = 'completed'
    GROUP BY channel
)
SELECT COALESCE(s.channel, r.channel) AS channel, s.source_revenue, r.reported_revenue,
       CASE WHEN r.channel IS NULL THEN 'missing in report'
            WHEN s.channel IS NULL THEN 'not in source'
            WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match'
            ELSE 'mismatch' END AS status
FROM s
FULL JOIN ai_report r ON r.channel = s.channel
ORDER BY channel;
```

## Lỗi thường gặp

- xuất phát từ báo cáo nên không bao giờ phát hiện kênh bị báo cáo bỏ quên
- tính cả đơn đã hủy vào nguồn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
