# Conditional Aggregation

Most report questions are "total / count / average **of the rows that match**": revenue of the North region, orders of the web shop, sales of March. The `…IFS` family answers them without filtering or helper columns.

## 1. The IFS family

| Function | Returns | Shape |
|---|---|---|
| `SUMIFS` | sum | `SUMIFS(sum_range, range1, criteria1, range2, criteria2, …)` |
| `COUNTIFS` | number of rows | `COUNTIFS(range1, criteria1, …)` |
| `AVERAGEIFS` | average | `AVERAGEIFS(avg_range, range1, criteria1, …)` |
| `MAXIFS` / `MINIFS` | largest / smallest | `MAXIFS(max_range, range1, criteria1, …)` |

![Anatomy of SUMIFS](/lessons/excel-conditional-aggregation/sumifs-anatomy.svg)

- Every range has the **same size** (rows 2-31 here).
- All conditions must be TRUE together (AND).
- `AVERAGEIFS` and `MAXIFS` ignore blank cells of the value range; `AVERAGEIFS` returns `#DIV/0!` when no row matches.
- The older `SUMIF(range, criteria, sum_range)` has the sum range **last**. Prefer SUMIFS: one shape for every case.

```text
=SUMIFS(sales!$H$2:$H$31, sales!$C$2:$C$31, $A2, sales!$J$2:$J$31, "No")
```

## 2. Criteria

| Criteria | Meaning |
|---|---|
| `"North"` or `$A2` | equal to (text is not case-sensitive) |
| `">=100"` | number comparison, written as text |
| `">="&settings!$C$2` | comparison with a cell: join the operator and the cell with `&` |
| `"<>"` | not blank; `""` = blank |
| `"NOVA-*"` | wildcard: `*` any characters, `?` one character |
| `settings!$D$2&"*"` | starts with the text of a cell |

Writing `">=settings!C2"` inside the quotes compares with the text "settings!C2", not with the cell.

## 3. Report layout: labels + one formula

Put the segments as labels (column A: regions, months…) and reference the label in the criteria:

![A cross-tab report from one formula](/lessons/excel-conditional-aggregation/report-layout.svg)

```text
B2: =SUMIFS(sales!$H$2:$H$31, sales!$C$2:$C$31, $A2, sales!$J$2:$J$31, "No")
```

Data ranges are **absolute**; the label is `$A2` (column fixed, row moving), so B2 fills down to every region.

For a **cross-tab** (regions down, product lines across), fix the column of the left label and the row of the top label:

```text
B2: =SUMIFS(sales!$H$2:$H$31, sales!$C$2:$C$31, $A2, sales!$E$2:$E$31, B$1)
```

## 4. Date windows

Dates are numbers, so a period is two conditions on the same date column:

```text
=SUMIFS(rev, dates, ">="&settings!$A$2, dates, "<="&settings!$B$2)        both ends included
=SUMIFS(rev, dates, ">="&$A2, dates, "<="&EOMONTH($A2,0))                 the month of A2
```

`EOMONTH(date, 0)` = last day of the month; `EOMONTH(date, -1)+1` = first day.

## 5. OR conditions

Conditions inside one SUMIFS are combined with AND, so `region = North` **and** `region = East` never matches. For OR, add one SUMIFS per value:

```text
=SUMIFS(rev, region, "North", channel, "Online") + SUMIFS(rev, region, "East", channel, "Online")
```

## 6. Share of total

```text
=ROUND(SUMIFS(rev, region, $A2, ret, "No") / SUMIFS(rev, ret, "No"), 4)
```

Numerator and denominator must use the **same filter** (here: kept sales), otherwise the shares do not add up to 100%.
