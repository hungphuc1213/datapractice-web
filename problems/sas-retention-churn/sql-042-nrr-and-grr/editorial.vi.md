## Hướng giải

1. Bắt đầu từ các dòng của tháng 6/2025 rồi tìm lại đúng tài khoản đó sau một năm.
2. `COALESCE(…, 0)` biến khách đã rời đi thành MRR 0.
3. `LEAST(after, before)` đặt mức trần cho từng tài khoản.

## Query tham khảo

```sql
WITH c AS (
    SELECT s.segment, s.account, s.mrr AS before, COALESCE(e.mrr, 0) AS after
    FROM account_mrr s LEFT JOIN account_mrr e ON e.account = s.account AND e.month = DATE '2026-06-01'
    WHERE s.month = DATE '2025-06-01'
)
SELECT segment, COUNT(*) AS accounts, ROUND(COUNT(*) FILTER (WHERE after > 0) * 100.0 / COUNT(*), 1) AS logo_retention_pct,
       ROUND(SUM(LEAST(after, before)) * 100.0 / SUM(before), 1) AS grr_pct, ROUND(SUM(after) * 100.0 / SUM(before), 1) AS nrr_pct
FROM c GROUP BY segment ORDER BY segment;
```

## Lỗi thường gặp

- lấy toàn bộ MRR 2026 chia cho MRR 2025, gồm cả khách mới
- để phần mở rộng che mất phần mất đi trong GRR
- chỉ giữ tài khoản có mặt ở cả hai tháng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
