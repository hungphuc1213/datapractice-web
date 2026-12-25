## Hướng giải

1. Bắt đầu từ `source_costs` rồi `LEFT JOIN` hồ sơ.
2. Sau khi join, chi phí bị lặp: lấy `MAX`, không lấy `SUM`.
3. `COUNT(cột)` bỏ qua NULL.

## Query tham khảo

```sql
SELECT c.source, COUNT(a.application_id) AS applicants, COUNT(*) FILTER (WHERE a.interviewed = 'yes') AS interviewed,
       COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')) AS offers, COUNT(*) FILTER (WHERE a.offer = 'accepted') AS hires,
       ROUND(COUNT(*) FILTER (WHERE a.offer = 'accepted') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')), 0), 1) AS offer_acceptance_pct,
       ROUND(MAX(c.cost) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer = 'accepted'), 0), 0) AS cost_per_hire
FROM source_costs c LEFT JOIN applications a ON a.source = c.source GROUP BY c.source ORDER BY c.source;
```

## Lỗi thường gặp

- cộng chi phí theo từng hồ sơ
- inner join che mất nguồn tốn tiền mà không có ai
- COUNT(*) ghi một ứng viên cho nguồn không có hồ sơ

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
