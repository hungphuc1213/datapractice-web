## Hướng làm

1. Tách mỗi bình luận thành các từ: `REGEXP_SPLIT_TO_TABLE(comment, '\s+')` trả về mỗi từ một dòng (dùng với `CROSS JOIN LATERAL`).
2. Chuẩn hóa từng từ: `LOWER` trước, rồi xóa mọi ký tự không phải chữ cái bằng `REGEXP_REPLACE(..., '[^a-z]', '', 'g')`.
3. Giữ các từ có ít nhất 5 chữ cái, rồi nhóm theo từ.
4. `COUNT(*)` cho số lần xuất hiện; `COUNT(DISTINCT trip_id)` cho biết bao nhiêu chuyến dùng từ đó. Giữ các từ xuất hiện ở ít nhất 2 chuyến (`HAVING`).

## Câu truy vấn mẫu

```sql
WITH words AS (
    SELECT
        f.trip_id,
        REGEXP_REPLACE(LOWER(w.piece), '[^a-z]', '', 'g') AS word
    FROM trip_feedback f
    CROSS JOIN LATERAL REGEXP_SPLIT_TO_TABLE(f.comment, '\s+') AS w(piece)
)
SELECT
    word,
    COUNT(*)                AS occurrences,
    COUNT(DISTINCT trip_id) AS trip_count
FROM words
WHERE LENGTH(word) >= 5
GROUP BY word
HAVING COUNT(DISTINCT trip_id) >= 2
ORDER BY occurrences DESC, trip_count DESC, word;
```

## Lỗi thường gặp

- LENGTH(word) > 5 → loại mất các từ 5 chữ cái
- Xóa ký tự ngoài a-z trước khi LOWER → chữ in hoa bị xóa mất ('Driver' → 'river')
- COUNT(trip_id) không có DISTINCT → từ lặp lại / nhiều bình luận cho một chuyến bị đếm nhiều lần

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
