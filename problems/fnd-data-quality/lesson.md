# Data Quality & Governance

"Garbage in, garbage out": a perfect query on bad data gives a confident wrong answer. This lesson gives you a vocabulary to describe data problems precisely, and shows who is responsible for fixing them.

## 1. Six dimensions of data quality

| Dimension | Question | Example of a problem |
|---|---|---|
| **Completeness** | Is all the expected data there? | 20% of customers have no city; yesterday's orders from one store are missing |
| **Accuracy** | Does the value match reality? | A customer's birth year is 1890; a price was typed as 5,500,000 instead of 55,000 |
| **Consistency** | Is the same fact recorded the same way everywhere? | "HCMC", "Ho Chi Minh", "TP.HCM" in one column; revenue differs between the CRM and the warehouse |
| **Timeliness** | Is the data up to date when it is needed? | The morning sales dashboard still shows the day before yesterday |
| **Validity** | Does the value follow the expected format and rules? | An email without "@"; an order date in the future; a negative quantity |
| **Uniqueness** | Is each real-world thing recorded once? | The same order appears twice after a pipeline retry; one customer has three accounts |

![The six dimensions of data quality](/lessons/fnd-data-quality/quality-dimensions.svg)

Naming the dimension helps you report the issue clearly ("validity issue: 312 orders have a delivery date before the order date") instead of "the data is wrong".

## 2. How to spot problems quickly

Before any analysis, run a few checks:

- Count rows and compare with what you expect (yesterday, last week, another source).
- Count missing values per column.
- Count duplicates on the column that should be unique.
- Look at minimum and maximum values for numbers and dates.
- List the distinct values of category columns.

These checks take minutes and catch most issues. The Data Cleaning lessons in the SQL, Excel and Python courses show how to do them.

## 3. Data governance

**Data governance** is the set of roles, rules and documents that keep data trustworthy and used correctly. Three pieces matter most for an analyst:

- **Data owner**: the person or team accountable for a dataset (for example, the payments team owns transaction data). When you find a problem, the owner decides how it is fixed at the source.
- **Data dictionary**: a document that describes every table and column: meaning, type, allowed values, source, owner, refresh time. It answers "what does `status = 3` mean?" without asking around.
- **Metric definitions**: one agreed formula for each KPI ("active user = opened the app at least once in the last 30 days"), so every team reports the same number.

Example of a data dictionary entry:

| Column | Type | Meaning | Allowed values | Owner |
|---|---|---|---|---|
| `orders.status` | text | Latest state of the order | `pending`, `completed`, `cancelled`, `refunded` | Order team |

## Key takeaways

- Six dimensions: completeness, accuracy, consistency, timeliness, validity, uniqueness.
- Run quick checks (row counts, missing values, duplicates, min / max, distinct values) before analysing.
- Governance: data owners fix problems at the source; the data dictionary and metric definitions keep everyone on the same meaning.
