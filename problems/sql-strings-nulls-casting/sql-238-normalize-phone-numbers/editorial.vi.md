## Hướng giải

1. `REGEXP_REPLACE(phone, '[^0-9]', '', 'g')` xóa mọi ký tự không phải chữ số (`g` = mọi vị trí khớp).
2. Chỉ thay 84 ở đầu: kiểm tra `LIKE '84%'` rồi ghép lại `'0' || SUBSTRING(digits FROM 3)`.
3. Kiểm tra hợp lệ bằng LENGTH và điều kiện tiền tố.

## Query tham khảo

```sql
WITH p AS (
    SELECT lead_id, REGEXP_REPLACE(phone, '[^0-9]', '', 'g') AS digits
    FROM leads
    WHERE phone IS NOT NULL
), c AS (
    SELECT lead_id,
           CASE WHEN digits LIKE '84%' THEN '0' || SUBSTRING(digits FROM 3) ELSE digits END AS phone_clean
    FROM p
)
SELECT lead_id, phone_clean,
       CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
FROM c
ORDER BY lead_id;
```

## Lỗi thường gặp

- giữ nguyên mã quốc gia 84
- REPLACE xóa mọi '84' trong số, không chỉ ở đầu
- chỉ xóa khoảng trắng nên còn dấu '+' và ngoặc

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
