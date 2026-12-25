## Hướng giải

1. Gộp lượt đăng nhập theo tài khoản trước.
2. `LEFT JOIN` từ bảng tài khoản để giữ tài khoản im lặng.
3. So sánh bằng giá trị chưa làm tròn.

## Query tham khảo

```sql
WITH u AS (SELECT account, COUNT(DISTINCT user_id) AS used FROM logins WHERE login_date > DATE '2026-06-30' - 30 GROUP BY account)
SELECT a.account, a.seats, COALESCE(u.used, 0) AS seats_used, ROUND(COALESCE(u.used, 0) * 100.0 / a.seats, 1) AS utilisation_pct,
       CASE WHEN COALESCE(u.used, 0) >= 0.9 * a.seats THEN 'Offer more seats' WHEN COALESCE(u.used, 0) < 0.5 * a.seats THEN 'Downgrade risk' ELSE 'Healthy' END AS action,
       (a.seats - COALESCE(u.used, 0)) * a.price_per_seat AS unused_mrr
FROM accounts a LEFT JOIN u ON u.account = a.account ORDER BY unused_mrr DESC, a.account;
```

## Lỗi thường gặp

- đếm lượt đăng nhập nên mười lần vào của một người lấp đầy mười seat
- tính cả người đã rời team từ mấy tháng trước
- inner join làm mất đúng tài khoản không ai dùng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
