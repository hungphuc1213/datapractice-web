## Approach

1. Add up the payments per invoice first.
2. `LEFT JOIN` keeps invoices without any payment.
3. Subtracting two dates gives the age in days.

## Reference query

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

## Common mistakes

- joins the payments without adding them up: an invoice paid in two parts is counted twice
- forgets partly paid invoices

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
