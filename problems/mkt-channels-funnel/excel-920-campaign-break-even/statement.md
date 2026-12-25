# Which Campaigns Earn Money?

> Topic: **Channels and Funnel** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The weekly meeting looks at ROAS. The products behind the campaigns have very different margins, so the same ROAS can mean a profit or a loss.

## Data

**Sheet `campaigns`** — 6 campaigns in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `campaign` | text | Campaign |
| B | `spend` | number (integer) | Advertising cost (thousand VND) |
| C | `orders` | number (integer) | Orders |
| D | `revenue` | number (integer) | Revenue (thousand VND) |
| E | `margin` | number | Margin before advertising (0.3 = 30%) |

## Answer sheet

Fill the highlighted cells **A2:E7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `campaigns`; `campaign` is a reference to `campaigns!A2`, `campaigns!A3`…

## Requirements

- `cpa` = `spend` ÷ `orders`. Write `no orders` when there are none.
- `profit` = `revenue` × `margin` − `spend`.
- `decision` = `Scale` when the profit is above 0, whatever the ROAS.

## Output

Answer table (range A1:E7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `campaign` | Campaign |
| 2 | `cpa` | spend ÷ orders, 1 decimal, or `no orders` |
| 3 | `roas` | revenue ÷ spend, 2 decimals |
| 4 | `profit` | profit after advertising, 0 decimals |
| 5 | `decision` | Scale or Fix or stop |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| campaign | cpa | roas | profit | decision |
|---|---|---|---|---|
| Video | 169 | 2.73 | -4379 | Fix or stop |
| Search | 128 | 4.14 | 14104 | Scale |
| Influencer | 88.6 | 1.48 | -17334 | Fix or stop |
| Outlet ads | 181.8 | 11.33 | 5755 | Scale |
| Banner | no orders | 0 | -33000 | Fix or stop |
| Newsletter | 94.7 | 2.12 | -6185 | Fix or stop |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF`, `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
