## Hướng giải

1. `ILIKE` là LIKE không phân biệt hoa thường của PostgreSQL; `%` khớp với chuỗi bất kỳ.
2. Chứa → `'%nguyen%'`; bắt đầu bằng → `'facebook%'`.
3. Làm sạch tên hiển thị bằng `INITCAP(TRIM(full_name))`.

## Query tham khảo

```sql
SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source
FROM leads
WHERE full_name ILIKE '%nguyen%'
  AND source ILIKE 'facebook%'
ORDER BY lead_id;
```

## Lỗi thường gặp

- LIKE phân biệt hoa thường: bỏ sót NGUYEN và facebook ads
- dùng OR giữa hai điều kiện
- dùng ILIKE cho tên nhưng LIKE cho source: bỏ sót 'facebook ads'

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
