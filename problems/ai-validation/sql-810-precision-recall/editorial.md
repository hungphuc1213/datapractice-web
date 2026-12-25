## Approach

1. Build the list of labels from both columns with UNION.
2. Compare every label with every ticket and count the three cases with FILTER.
3. NULLIF avoids a division by zero for a label that is never predicted.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Compute precision and recall for each label of the classifier.
Take the list of labels from human_label and ai_label together, so that a label the model never predicts still has a row.
```

## Reference query

```sql
WITH l AS (
    SELECT human_label AS label FROM golden_set
    UNION
    SELECT ai_label FROM golden_set
),
c AS (
    SELECT l.label,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp,
           COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
           COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn
    FROM l
    CROSS JOIN golden_set g
    GROUP BY l.label
)
SELECT label, tp, fp, fn,
       ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS precision,
       ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS recall
FROM c
ORDER BY label;
```

## Common mistakes

- lists only predicted labels, so the label the model always misses is hidden
- swaps precision and recall

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
