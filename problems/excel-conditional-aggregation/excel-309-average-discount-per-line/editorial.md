## Approach

1. `AVERAGEIFS` skips blank cells of the average range, so it averages only the discounted sales.
2. `=ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A2),4)`.
3. When nothing matches, AVERAGEIFS divides by 0: wrap it in `IFERROR(…,0)` and fill down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=IFERROR(ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A2),4),0)",
  "B3": "=IFERROR(ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A3),4),0)",
  "B4": "=IFERROR(ROUND(AVERAGEIFS(sales!$I$2:$I$31,sales!$E$2:$E$31,$A4),4),0)"
}
```

## Common mistakes

- Divides by every sale of the line -> blank means no discount was given, it must not pull the average down
- Averages the whole column -> the average is per product line
- Does not catch the error -> a line without any discount shows #DIV/0! instead of 0

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
