## Hướng giải

1. Số dư là ảnh chụp tại một thời điểm: không bao giờ cộng theo thời gian.
2. Tìm `MAX(balance_date)` theo tháng rồi join lại để giữ một ngày chung.
3. Dùng `FILTER` cho phần CASA rồi chia cho tổng tiền gửi.

## Query tham khảo

```sql
WITH last_day AS (SELECT MAX(balance_date) AS d FROM daily_balances GROUP BY DATE_TRUNC('month', balance_date))
SELECT DATE_TRUNC('month', b.balance_date)::date AS month,
       COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) AS casa_balance, SUM(b.balance) AS total_deposits,
       ROUND(COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) * 100.0 / SUM(b.balance), 2) AS casa_ratio_pct
FROM daily_balances b JOIN last_day l ON l.d = b.balance_date GROUP BY 1 ORDER BY 1;
```

## Lỗi thường gặp

- cộng số dư nhiều ngày: số dư là số thời điểm, không phải số phát sinh
- lấy ngày cuối của từng tài khoản nên tài khoản đã đóng vẫn bị tính

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
