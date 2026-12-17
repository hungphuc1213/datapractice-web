## Approach

1. `ROWS` counts rows; `RANGE` with an INTERVAL offset compares the ORDER BY **values** (here dates).
2. `RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW` = every row whose day is within the 6 days before, plus today.
3. Partition by kitchen so each kitchen has its own window.

## Reference query

```sql
SELECT
    kitchen, day, boxes,
    SUM(boxes) OVER (
        PARTITION BY kitchen
        ORDER BY day
        RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
    ) AS boxes_7d
FROM daily_boxes
ORDER BY kitchen, day;
```

## Common mistakes

- ROWS 6 PRECEDING takes the last 7 rows, which can span more than 7 days
- INTERVAL '7 days' PRECEDING makes an 8-day window
- no PARTITION BY: the window mixes kitchens

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
