## Approach

1. `end_date` compared with a timestamp means midnight at the start of that day.
2. Use a half-open interval: >= start and < the day after the end.
3. Test the two boundaries on purpose: 21:35 on the last day and 00:00 on the next.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Total payments per method for the reporting period.
paid_at is a timestamp with a time of day. Take everything from the start of start_date to the end of end_date, with >= and <.
```

## Reference query

```sql
SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
       ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
FROM payments p
CROSS JOIN report_period r
WHERE p.paid_at >= r.start_date
  AND p.paid_at < r.end_date + 1
GROUP BY p.method
ORDER BY amount DESC, p.method;
```

## Common mistakes

- BETWEEN stops at 00:00:00 of the last day
- BETWEEN start AND end + 1 also takes midnight of the next day

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
