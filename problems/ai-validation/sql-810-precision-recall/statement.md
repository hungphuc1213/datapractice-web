# Precision and Recall of an AI Classifier

> Course: **AI for Data Analyst** · Topic: **Validation & Evaluation** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

Kite Commerce wants to route tickets automatically with an AI classifier. Two agents labelled a golden set by hand. The assistant's evaluation reports one figure per label and does not mention that a rare label is never predicted.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Compute precision and recall for each label of the classifier.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`golden_set`**

| Column | Type | Description |
|---|---|---|
| `ticket_id` | INTEGER | ticket |
| `human_label` | TEXT | verified label |
| `ai_label` | TEXT | label predicted by the model |

## Requirements

- One row per label that appears in `human_label` **or** `ai_label`.
- `tp` = both say the label, `fp` = only the model says it, `fn` = only the human says it.
- `precision` = tp / (tp + fp) × 100, `recall` = tp / (tp + fn) × 100 (2 decimals). NULL when the denominator is 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `label` | label |
| 2 | `tp` | true positives |
| 3 | `fp` | false positives |
| 4 | `fn` | false negatives |
| 5 | `precision` | precision (%) |
| 6 | `recall` | recall (%) |

**Sorting:** By `label` A→Z.

## Example output on the sample data (4/4 rows)

| label | tp | fp | fn | precision | recall |
|---|---|---|---|---|---|
| Delivery | 16 | 0 | 6 | 100 | 72.73 |
| Fraud | 0 | 0 | 2 | NULL | 0 |
| Quality | 4 | 4 | 0 | 50 | 100 |
| Refund | 9 | 6 | 2 | 60 | 81.82 |

## Need a hint?

> [!HINT] Hint 1
>
> The example output has one label more than the draft. In which column of `golden_set` can you find that label?

> [!HINT] Hint 2 (close to the answer)
>
> The list of labels must come from both columns: combine `human_label` and `ai_label` with `UNION`. The counting below it is already right.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
