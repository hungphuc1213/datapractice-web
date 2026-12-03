## Approach

1. Group by city; `COUNT(*)` gives all requests.
2. Pivot statuses into columns with conditional counts: `COUNT(*) FILTER (WHERE status = 'completed')`, same for cancelled and no_show.
3. Tipped percentage = trips with `tip > 0` divided by **completed** trips. Use `100.0 *` to avoid integer division.
4. Protect the division with `NULLIF(denominator, 0)` so a city without completed trips gives NULL instead of an error, then `ROUND(..., 1)`.

## Reference query

```sql
SELECT
    city,
    COUNT(*)                                       AS total_requests,
    COUNT(*) FILTER (WHERE status = 'completed')   AS completed_trips,
    COUNT(*) FILTER (WHERE status = 'cancelled')   AS cancelled_trips,
    COUNT(*) FILTER (WHERE status = 'no_show')     AS no_show_trips,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE tip > 0)
        / NULLIF(COUNT(*) FILTER (WHERE status = 'completed'), 0)
    , 1)                                           AS tipped_pct
FROM trips
GROUP BY city
ORDER BY city;
```

## Common mistakes

- 100 * int / int → the percentage is truncated to a whole number
- Divides by all requests instead of completed trips
- COUNT(tip) as tipped trips → a 0.00 tip is counted as a tip

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
