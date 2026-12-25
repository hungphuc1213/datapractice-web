# Share Data without Exposing People

> Course: **AI for Data Analyst** · Topic: **Data Privacy & Governance** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

Kite Commerce wants to paste a summary by city into an external AI tool. The privacy team applies a rule: the spending of a group with too few customers must be hidden, because someone could recognise a person behind the number.

You were in a hurry and sent the AI assistant one sentence:

```prompt-bad
Average spending per customer by city, and hide the small groups.
```

The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. Find the mistake and repair it. You do not have to start again from zero.

## Data

**`purchases`**

| Column | Type | Description |
|---|---|---|
| `purchase_id` | INTEGER | purchase |
| `customer_id` | INTEGER | customer |
| `city` | TEXT | city |
| `amount` | INTEGER | amount (VND) |

**`privacy_rules`**

| Column | Type | Description |
|---|---|---|
| `min_customers` | INTEGER | smallest group that may be shown (one row) |

## Requirements

- Per `city`: `customers` = number of **different** customers.
- `avg_spend` = total amount / customers (2 decimals), but NULL when `customers` < `min_customers`.
- `is_suppressed` = true when `avg_spend` is hidden by the rule.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | city |
| 2 | `customers` | different customers |
| 3 | `avg_spend` | spend per customer or NULL |
| 4 | `is_suppressed` | hidden by the rule |

**Sorting:** By `city` A→Z.

## Example output on the sample data (4/4 rows)

| city | customers | avg_spend | is_suppressed |
|---|---|---|---|
| Can Tho | 5 | 2222000 | false |
| Da Nang | 5 | 3258000 | false |
| Ha Noi | 6 | 1983333.33 | false |
| Hue | 2 | NULL | true |

## Need a hint?

> [!HINT] Hint 1
>
> Find the city whose `is_suppressed` differs from the example output. What does the draft count before it compares with `min_customers`?

> [!HINT] Hint 2 (close to the answer)
>
> The rule is about people, not purchases. Use `COUNT(DISTINCT p.customer_id)` in both places: `avg_spend` and `is_suppressed`.

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
