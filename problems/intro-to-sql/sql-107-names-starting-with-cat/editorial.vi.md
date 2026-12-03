## Hướng làm

1. Tên phải bắt đầu bằng **từ** "Cat", chữ hoa thường bất kỳ: đưa tên về chữ thường bằng `LOWER(product_name)` rồi so `LIKE 'cat %'` (có dấu cách sau cat).
2. Dấu cách rất quan trọng: `'cat%'` sẽ khớp cả Catnip, Catalina hay Cats.
3. Loại combo ở bất kỳ đâu trong tên: `LOWER(product_name) NOT LIKE '%bundle%'`.

## Câu truy vấn mẫu

```sql
SELECT
    product_id,
    product_name
FROM products
WHERE LOWER(product_name) LIKE 'cat %'
  AND LOWER(product_name) NOT LIKE '%bundle%';
```

## Lỗi thường gặp

- LIKE 'Cat %' (phân biệt hoa thường) → sót 'CAT ...' và 'cat ...'
- Quên loại combo
- LIKE 'cat%' không có dấu cách → bắt cả Catnip/Catalina/Cats

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
