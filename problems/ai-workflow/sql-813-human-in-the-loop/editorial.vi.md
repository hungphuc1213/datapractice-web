## Hướng giải

1. CASE dừng ở điều kiện đúng đầu tiên: thứ tự chính là một phần của quy định.
2. Viết luồng tự động với đủ cả hai điều kiện.
3. Kiểm tra các biên: confidence đúng 0.90 và số tiền đúng bằng ngưỡng.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Chia các yêu cầu hoàn tiền thành auto, review, manual theo routing_rules và tính tỷ lệ sai.
Từ mức review_amount trở lên luôn cần người duyệt, dù confidence cao. Dưới review_min thì luôn là manual.
```

## Query tham khảo

```sql
WITH r AS (
    SELECT CASE WHEN d.confidence < p.review_min THEN 'manual'
                WHEN d.confidence >= p.auto_min AND d.amount < p.review_amount THEN 'auto'
                ELSE 'review' END AS route,
           d.amount, d.is_correct
    FROM ai_decisions d
    CROSS JOIN routing_rules p
)
SELECT route, COUNT(*) AS cases, SUM(amount) AS amount,
       ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate
FROM r
GROUP BY route
ORDER BY route;
```

## Lỗi thường gặp

- xét điểm tin cậy trước số tiền nên khoản hoàn lớn được duyệt tự động
- dùng > tại các ngưỡng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
