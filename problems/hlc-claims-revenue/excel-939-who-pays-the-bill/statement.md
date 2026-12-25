# Who Pays the Hospital Bill?

> Topic: **Insurance Claims and Revenue** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. A bill of 10 million does not mean 10 million in the bank. Split each bill between the insurer, the patient and the part the hospital has to write off.

## Data

**Sheet `bills`** — 6 bills in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `bill` | text | Bill |
| B | `insurer` | text | Insurer, `None` = the patient has no insurance |
| C | `charge` | number (integer) | Amount charged by the hospital (thousand VND) |
| D | `tariff` | number (integer) | Highest amount an insurer accepts (thousand VND) |
| E | `cost` | number (integer) | Cost of the treatment (thousand VND) |

**Sheet `insurers`** — 3 insurers in rows 2-4

| Column | Name | Type | Description |
|---|---|---|---|
| A | `insurer` | text | Insurer |
| B | `coverage` | numeric(8,4) | Share the insurer pays (0.8 = 80%) |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `bills`; `bill` is a reference to `bills!A2`, `bills!A3`…

## Requirements

- `approved` = the smaller of `charge` and `tariff`. A patient without insurance (`None`) owes the full charge.
- `insurer_pays` = approved × coverage of the insurer, 0 without insurance.
- `margin` uses the approved amount, because the rest is never paid.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `bill` | Bill |
| 2 | `approved` | amount that is accepted |
| 3 | `insurer_pays` | approved × coverage, 0 decimals |
| 4 | `patient_pays` | rest of the approved amount |
| 5 | `written_off` | charge that nobody pays |
| 6 | `margin` | approved − cost |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| bill | approved | insurer_pays | patient_pays | written_off | margin |
|---|---|---|---|---|---|
| BL-101 | 8000 | 6400 | 1600 | 2000 | -1000 |
| BL-102 | 25000 | 17500 | 7500 | 0 | 7500 |
| BL-103 | 17900 | 16110 | 1790 | 2000 | 2975 |
| BL-104 | 15500 | 12400 | 3100 | 0 | 3100 |
| BL-105 | 5200 | 0 | 5200 | 0 | 1560 |
| BL-106 | 9200 | 6440 | 2760 | 4000 | 1280 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
