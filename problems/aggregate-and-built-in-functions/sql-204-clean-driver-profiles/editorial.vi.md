## Hướng làm

1. Làm sạch từng cột văn bản trong một CTE để dùng lại giá trị đã làm sạch: `TRIM` bỏ khoảng trắng hai đầu, `REGEXP_REPLACE(x, '\s+', ' ', 'g')` gộp khoảng trắng bên trong, `INITCAP` sửa chữ hoa thường.
2. Biển số: cắt khoảng trắng, viết hoa, và xóa dấu chấm bằng `REPLACE(..., '.', '')`.
3. Dòng xe: biến chuỗi rỗng thành NULL bằng `NULLIF(..., '')` để sau đó gắn nhãn 'Unknown'.
4. Ở SELECT cuối, tính `LENGTH(full_name)` trên tên **đã làm sạch** và tạo nhãn bằng `||`, dùng `COALESCE(vehicle_model, 'Unknown')` (nối với NULL ra NULL).

## Câu truy vấn mẫu

```sql
WITH cleaned AS (
    SELECT
        driver_id,
        INITCAP(REGEXP_REPLACE(TRIM(full_name), '\s+', ' ', 'g'))                     AS full_name,
        REPLACE(UPPER(TRIM(plate_number)), '.', '')                                    AS plate,
        INITCAP(NULLIF(REGEXP_REPLACE(TRIM(vehicle_model), '\s+', ' ', 'g'), ''))     AS vehicle_model
    FROM drivers
    WHERE home_city = 'Lumora'
)
SELECT
    driver_id,
    full_name,
    plate,
    vehicle_model,
    LENGTH(full_name)                                AS name_length,
    plate || ' - ' || COALESCE(vehicle_model, 'Unknown') AS card_label
FROM cleaned;
```

## Lỗi thường gặp

- Không có NULLIF → dòng xe rỗng thành '' thay vì NULL và nhãn mất chữ 'Unknown'
- || không có COALESCE → card_label là NULL khi thiếu dòng xe
- LENGTH của full_name gốc → khoảng trắng thừa cũng bị đếm

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
