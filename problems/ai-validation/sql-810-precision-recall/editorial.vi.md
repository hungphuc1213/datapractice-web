## Hướng giải

1. Lập danh sách nhãn từ cả hai cột bằng UNION.
2. So từng nhãn với từng ticket và đếm ba trường hợp bằng FILTER.
3. NULLIF tránh chia cho 0 với nhãn không bao giờ được dự đoán.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Tính precision và recall cho từng nhãn của bộ phân loại.
Lấy danh sách nhãn từ cả human_label và ai_label, để nhãn mà mô hình chưa từng dự đoán vẫn có một dòng.
```

## Query tham khảo

```sql
WITH l AS (
    SELECT human_label AS label FROM golden_set
    UNION
    SELECT ai_label FROM golden_set
),
c AS (
    SELECT l.label,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp,
           COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn
    FROM l
    CROSS JOIN golden_set g
    GROUP BY l.label
)
SELECT label, tp, fp, fn,
       ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS precision,
       ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS recall
FROM c
ORDER BY label;
```

## Lỗi thường gặp

- chỉ liệt kê nhãn được dự đoán nên giấu mất nhãn mà mô hình luôn bỏ sót
- đảo precision và recall

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
