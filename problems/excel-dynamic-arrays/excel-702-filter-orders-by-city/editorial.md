## Approach

1. `FILTER(array, include, if_empty)`: `include` is a column of TRUE/FALSE with the same rows as `array`.
2. `sales!C2:C21=settings!$A$2` compares every city with the setting at once and returns 20 TRUE/FALSE.
3. `=FILTER(sales!A2:E21,sales!C2:C21=settings!$A$2,"None")` in A2; the matching rows spill with all 5 columns.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=FILTER(sales!A2:E21,sales!C2:C21=settings!$A$2,\"None\")"
}
```

## Common mistakes

- Tests sales!C1:C20 -> the condition is one row above the data, so the wrong orders come out
- Types "Hanoi" -> the city to show is the one in settings!A2 and changes between tests
- Has no 3rd argument -> when no order matches FILTER returns #CALC! instead of "None"

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
