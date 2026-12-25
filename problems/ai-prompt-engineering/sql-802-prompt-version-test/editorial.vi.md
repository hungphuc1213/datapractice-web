## Hướng giải

1. Xác định grain trước: điểm số cần một dòng cho mỗi câu hỏi và phiên bản.
2. ROW_NUMBER sắp theo run_no giảm dần để đánh dấu lần chạy cuối.
3. Chỉ tổng hợp các dòng có rn = 1.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
So sánh độ chính xác của ba phiên bản prompt trong bảng prompt_runs.
Một câu hỏi có thể được chạy nhiều lần với cùng phiên bản. Chỉ chấm lần chạy có run_no lớn nhất của mỗi cặp case_id và prompt_version.
```

## Query tham khảo

```sql
WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC) AS rn
    FROM prompt_runs
)
SELECT prompt_version, COUNT(*) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
       ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
       ROUND(AVG(total_tokens), 2) AS avg_tokens
FROM ranked
WHERE rn = 1
GROUP BY prompt_version
ORDER BY accuracy DESC, prompt_version;
```

## Lỗi thường gặp

- chấm mọi lần chạy thay vì lần chạy cuối của mỗi câu
- giữ lần chạy đầu thay vì lần cuối

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
