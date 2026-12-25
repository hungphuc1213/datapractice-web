# A Table That Protects Patients

> Topic: **Quality and Patient Safety** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The city wants a table of patients by district and diagnosis. In a small district everyone knows who the two epilepsy patients are. And if only one cell is hidden, anyone can calculate it from the total.

## Data

**`visits`**

| Column | Type | Description |
|---|---|---|
| `patient_id` | str | Patient (pseudonym); a patient can have several visits |
| `district` | str | District |
| `diagnosis` | str | Diagnosis |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(visits):
    ...
```

## Requirements

- Count **different** patients per district and diagnosis. Pairs without patients have no row.
- `shown` is text: a count below 5 is written as `<5`, other counts as they are.
- If a district has **exactly one** `<5`, also write `hidden` for its smallest other count (tie: `diagnosis` A→Z). Then the first cell cannot be calculated from the total.
- `district_total` = sum of all real counts of the district.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `district` | District |
| 2 | `diagnosis` | Diagnosis |
| 3 | `shown` | Number to publish, as text |
| 4 | `district_total` | Total of the district |

**Sorting:** `district`, then `diagnosis`. **Row order is checked.**

## Example output on the sample data (10/19 rows)

| district | diagnosis | shown | district_total |
|---|---|---|---|
| An Phu | Asthma | hidden | 70 |
| An Phu | Diabetes | 21 | 70 |
| An Phu | Epilepsy | <5 | 70 |
| An Phu | Hypertension | 33 | 70 |
| Binh Minh | Asthma | 9 | 47 |
| Binh Minh | Diabetes | 10 | 47 |
| Binh Minh | Epilepsy | 7 | 47 |
| Binh Minh | Hypertension | 21 | 47 |
| Cam Ha | Asthma | <5 | 29 |
| Cam Ha | Diabetes | 10 | 29 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
