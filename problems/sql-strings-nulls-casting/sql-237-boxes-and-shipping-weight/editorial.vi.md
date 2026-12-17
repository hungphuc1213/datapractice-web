## Hướng giải

1. `CEIL(x)` làm tròn lên; ép về numeric trước để phép chia không bị cắt sẵn.
2. Làm tròn lên nửa đơn vị: nhân 2, `CEIL`, chia 2.
3. Bảo vệ phép chia bằng `NULLIF(…, 0)` cho lô rỗng.

## Query tham khảo

```sql
WITH b AS (
    SELECT shipment_id, course_kits, kits_per_box, weight_kg,
           CEIL(course_kits::numeric / kits_per_box)::int AS boxes
    FROM shipments
)
SELECT
    shipment_id,
    boxes,
    CEIL(weight_kg * 2) / 2                                          AS billable_kg,
    ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1)  AS fill_rate
FROM b
ORDER BY shipment_id;
```

## Lỗi thường gặp

- chia số nguyên làm tròn xuống số thùng
- ROUND thay vì CEIL: 13 / 6 = 2.17 ra 2 thùng
- làm tròn khối lượng lên kg nguyên

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
