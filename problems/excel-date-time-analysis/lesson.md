# Date & Time Analysis

## 1. Dates are numbers

Excel stores a date as the number of days since 1900: 2026-07-15 is **46218**. A time is a fraction of a day: 12:00 = 0.5, 18:00 = 0.75. A timestamp is both: 46218.75 = 2026-07-15 18:00. The cell format only changes how the number is displayed.

![Dates are serial numbers](/lessons/excel-date-time-analysis/date-serial.svg)

That is why date maths is plain arithmetic:

```text
=D2-C2                 nights between check-in and check-out
=C2-settings!$B$2      a date 2 days earlier
=C2-settings!$A$2      days from the report date (negative = in the past)
```

**Never build a report on `TODAY()`**: it changes every day, so nobody can check yesterday's numbers. Put the report date in a cell.

## 2. Taking dates apart and building them

| Function | Example (2026-07-15 18:30) |
|---|---|
| `YEAR`, `MONTH`, `DAY` | 2026, 7, 15 |
| `WEEKDAY(d, 2)` | 3 (Monday = 1 … Sunday = 7) — the default type 1 starts on **Sunday** |
| `DATE(y, m, d)` | builds a date: `DATE(YEAR(d),MONTH(d),1)` = first day of the month |
| `INT(ts)` | the date part of a timestamp (rounds **down**) |
| `HOUR`, `MINUTE` | 18, 30 |

## 3. Month ends and month steps

![Month ends and month steps](/lessons/excel-date-time-analysis/month-steps.svg)

```text
=EOMONTH(d, 0)        last day of d's month
=EOMONTH(d, -1)+1     first day of d's month
=EOMONTH(d, 1)        last day of next month
=EDATE(d, 3)          same day 3 months later (Jan 31 + 1 month = Feb 28)
```

## 4. Differences

```text
=DATEDIF(start, end, "Y")      complete years (the anniversary counts)
=DATEDIF(start, end, "M")      complete months
=NETWORKDAYS(start, end, holidays)   Monday-Friday, both ends included, minus holidays
```

`YEAR(end)-YEAR(start)` is **not** an age: someone born in December has not had their birthday in July.

## 5. Periods

| Period | Formula |
|---|---|
| Calendar quarter | `ROUNDUP(MONTH(d)/3, 0)` |
| Fiscal year starting in April, named by its end year | `YEAR(EDATE(d, 9))` |
| Fiscal quarter (April = Q1) | `ROUNDUP(MONTH(EDATE(d, -3))/3, 0)` |

## 6. Intervals

Stays, subscriptions and contracts are intervals `[start, end)`. Two classic questions:

```text
Is D inside?          start <= D AND end > D
                      =COUNTIFS(starts, "<="&D, ends, ">"&D)
How many days inside a period [P1, P2)?
                      =MAX(0, MIN(end, P2) - MAX(start, P1))
```

Decide once whether the end date is included (check-out day: not a night) and apply it everywhere.
