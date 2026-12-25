## Hướng giải

1. Cộng các lần thanh toán theo hóa đơn trước.
2. `LEFT JOIN` giữ lại hóa đơn chưa trả lần nào.
3. Trừ hai ngày cho nhau sẽ ra tuổi nợ.

## Query tham khảo

```sql
WITH p AS (SELECT invoice_id, SUM(amount) AS paid FROM payments GROUP BY invoice_id),
o AS (
    SELECT i.payer, DATE '2026-06-30' - i.sent_on AS age, i.amount - COALESCE(p.paid, 0) AS open_amount
    FROM invoices i LEFT JOIN p ON p.invoice_id = i.invoice_id
)
SELECT payer, SUM(open_amount) AS open_amount, COALESCE(SUM(open_amount) FILTER (WHERE age <= 30), 0) AS days_0_30, COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 31 AND 60), 0) AS days_31_60,
       COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 61 AND 90), 0) AS days_61_90, COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) AS days_over_90,
       ROUND(COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) * 100.0 / SUM(open_amount), 1) AS over_90_pct
FROM o WHERE open_amount > 0 GROUP BY payer ORDER BY payer;
```

## Lỗi thường gặp

- nối thẳng các lần trả mà không cộng trước: hóa đơn trả hai lần bị tính hai lần
- bỏ quên hóa đơn mới trả một phần

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
