## Hướng giải

1. Phép tính với NULL cho ra NULL, và SUM âm thầm bỏ qua dòng đó.
2. Đổi rework về 0 bằng COALESCE trước khi trừ.
3. COUNT(rework_min) chỉ đếm những việc phải làm lại.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Tính số giờ và giá trị mà trợ lý AI tiết kiệm được theo từng loại công việc.
rework_min là NULL khi không phải làm lại, hãy tính là 0.
```

## Query tham khảo

```sql
WITH s AS (
    SELECT task_type, rework_min, manual_min - ai_min - review_min - COALESCE(rework_min, 0) AS saved_min
    FROM ai_tasks
)
SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.saved_min) / 60.0, 2) AS net_hours,
       ROUND(SUM(s.saved_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value,
       ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
FROM s
CROSS JOIN cost_settings c
GROUP BY s.task_type, c.hourly_cost, c.licence_cost
ORDER BY net_value DESC, s.task_type;
```

## Lỗi thường gặp

- rework NULL khiến số phút tiết kiệm thành NULL nên các việc làm tốt bị loại khỏi tổng
- bỏ qua thời gian làm lại

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
