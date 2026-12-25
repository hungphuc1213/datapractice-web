## Approach

1. Reconcile: the sum of `tickets` must equal the number of rows in the source.
2. LEFT JOIN keeps unmatched tickets and COALESCE sends them to review.
3. The shares then use all tickets as the denominator.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Count the tickets per approved label by joining tickets with label_map.
A label that is empty or not in label_map counts as 'Needs review'. The total number of tickets must not change.
```

## Reference query

```sql
SELECT COALESCE(m.clean_label, 'Needs review') AS label, COUNT(*) AS tickets,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
FROM tickets t
LEFT JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
GROUP BY COALESCE(m.clean_label, 'Needs review')
ORDER BY tickets DESC, label;
```

## Common mistakes

- INNER JOIN drops every ticket whose label is not in the map
- compares raw labels, so spaces and capitals do not match

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
