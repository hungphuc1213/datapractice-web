# Back within 30 Days

> Course: **Healthcare Analytics** · Topic: **Quality and Patient Safety** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. A patient who returns soon after discharge may have gone home too early. The data runs until 30 June 2026, so the last discharges cannot be judged yet.

## Data

**`stays`**

| Column | Type | Description |
|---|---|---|
| `stay_id` | INTEGER | hospital stay |
| `patient_id` | TEXT | patient (pseudonym) |
| `department` | TEXT | department |
| `admitted_on` | DATE | admission |
| `discharged_on` | DATE | discharge |
| `planned` | TEXT | 'yes' when the admission was arranged in advance |
| `died` | TEXT | 'yes' when the patient died during the stay |

## Requirements

- Index stays: discharged from 2026-01-01 to **2026-05-31**, and the patient left alive.
- Readmitted = the same patient has an **unplanned** admission 1 to 30 days after the discharge, in **any** department.
- The readmission counts for the department that **discharged** the patient. `readmission_pct` with 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | department that discharged the patient |
| 2 | `discharges` | index stays |
| 3 | `readmitted` | followed by a readmission |
| 4 | `readmission_pct` | 30-day readmission rate |

**Sorting:** By `department` A→Z.

## Example output on the sample data (3/3 rows)

| department | discharges | readmitted | readmission_pct |
|---|---|---|---|
| Cardiology | 34 | 10 | 29.4 |
| Internal | 37 | 3 | 8.1 |
| Surgery | 22 | 2 | 9.1 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
