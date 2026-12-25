## Hướng giải

1. Chuẩn hóa khóa ở bước đầu rồi mới chia nhóm theo khóa sạch.
2. PARTITION BY gom mọi NULL vào một nhóm nên phải xử lý riêng.
3. Thêm record_id làm tiêu chí phụ để thứ tự luôn xác định.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Viết SQL khử trùng lặp khách hàng theo e-mail, giữ bản ghi mới nhất.
Hai e-mail chỉ khác chữ hoa hay khoảng trắng là cùng một khách. Bản ghi không có e-mail thì không so sánh được, hãy giữ lại tất cả.
```

## Query tham khảo

```sql
WITH k AS (
    SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at
    FROM customers_raw
),
r AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY email_key ORDER BY updated_at DESC, record_id DESC) AS rn
    FROM k
)
SELECT record_id, email_key, city, updated_at
FROM r
WHERE rn = 1 OR email_key IS NULL
ORDER BY record_id;
```

## Lỗi thường gặp

- chia nhóm theo e-mail thô và gộp mọi bản ghi không có e-mail thành một
- xóa mất khách không có e-mail

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
