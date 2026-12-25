## Hướng giải

1. Tạo mọi tổ hợp tháng và tài khoản, rồi nối MRR của tháng trước và tháng này.
2. Mỗi tổ hợp chỉ rơi vào đúng một nhóm, nên năm loại biến động cộng lại phải bằng thay đổi ròng.
3. Tháng trả tiền đầu tiên giúp phân biệt khách mới với khách quay lại.

## Query tham khảo

```sql
WITH months AS (SELECT generate_series(DATE '2026-02-01', DATE '2026-06-01', INTERVAL '1 month')::date AS month),
firsts AS (SELECT account, MIN(month) AS first_month FROM account_mrr GROUP BY account),
pairs AS (
    SELECT m.month, f.first_month, COALESCE(p.mrr, 0) AS before, COALESCE(c.mrr, 0) AS after
    FROM months m CROSS JOIN firsts f
    LEFT JOIN account_mrr p ON p.account = f.account AND p.month = (m.month - INTERVAL '1 month')::date
    LEFT JOIN account_mrr c ON c.account = f.account AND c.month = m.month
)
SELECT month, COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month = month), 0) AS new_mrr,
       COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month < month), 0) AS reactivation_mrr,
       COALESCE(SUM(after - before) FILTER (WHERE before > 0 AND after > before), 0) AS expansion_mrr,
       COALESCE(SUM(before - after) FILTER (WHERE after > 0 AND after < before), 0) AS contraction_mrr,
       COALESCE(SUM(before) FILTER (WHERE before > 0 AND after = 0), 0) AS churned_mrr,
       SUM(after - before) AS net_new_mrr
FROM pairs GROUP BY month ORDER BY month;
```

## Lỗi thường gặp

- tính khách quay lại là khách mới
- xuất phát từ các tài khoản đang trả tiền trong tháng nên churn luôn bằng 0

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
