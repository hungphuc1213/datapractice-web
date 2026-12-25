# The Weakest Step of the Onboarding

> Topic: **Activation and Product Usage** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Three teams each own one step of the onboarding. Every week the product meeting asks which of them should act first.

## Data

**Sheet `weeks`** — 6 weeks in rows 2-7

| Column | Name | Type | Description |
|---|---|---|---|
| A | `week` | text | Week of the sign-up |
| B | `signups` | number (integer) | Sign-ups |
| C | `created_project` | number (integer) | Created a project |
| D | `invited_team` | number (integer) | Also invited a teammate |
| E | `active_day_7` | number (integer) | Also active on day 7 |

## Answer sheet

Fill the highlighted cells **A2:F7** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `weeks`; `week` is a reference to `weeks!A2`, `weeks!A3`…

## Requirements

- `create_rate`, `invite_rate` and `return_rate` compare each step with the step **before** it.
- `activation_rate` compares the last step with the sign-ups.
- `weakest_step` names the step with the lowest of the three step rates.

## Output

Answer table (range A1:F7), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week` | Week |
| 2 | `create_rate` | created project ÷ sign-ups |
| 3 | `invite_rate` | invited ÷ created project |
| 4 | `return_rate` | active on day 7 ÷ invited |
| 5 | `activation_rate` | active on day 7 ÷ sign-ups |
| 6 | `weakest_step` | `Create project`, `Invite team` or `Come back` |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (6/6 rows)

| week | create_rate | invite_rate | return_rate | activation_rate | weakest_step |
|---|---|---|---|---|---|
| W23 | 0.791541 | 0.522901 | 0.693431 | 0.287009 | Invite team |
| W24 | 0.807317 | 0.570997 | 0.730159 | 0.336585 | Invite team |
| W25 | 0.807339 | 0.482955 | 0.411765 | 0.16055 | Come back |
| W26 | 0.515544 | 0.668342 | 0.714286 | 0.246114 | Create project |
| W27 | 0.769874 | 0.581522 | 0.700935 | 0.313808 | Invite team |
| W28 | 0.819549 | 0.637615 | 0.568345 | 0.296992 | Come back |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
