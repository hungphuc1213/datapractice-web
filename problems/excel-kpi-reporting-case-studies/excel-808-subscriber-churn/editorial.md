## Approach

1. Churn rate = leavers ÷ the customers who could leave, i.e. those at the start of the month.
2. `=ROUND(monthly!H2/monthly!G2,4)`, `=monthly!F2-monthly!H2`, `=monthly!G2+monthly!F2-monthly!H2`.
3. Check: customers_end of one month equals active_start of the next.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=monthly!A2",
  "B2": "=ROUND(monthly!H2/monthly!G2,4)",
  "C2": "=monthly!F2-monthly!H2",
  "D2": "=monthly!G2+monthly!F2-monthly!H2",
  "A3": "=monthly!A3",
  "B3": "=ROUND(monthly!H3/monthly!G3,4)",
  "C3": "=monthly!F3-monthly!H3",
  "D3": "=monthly!G3+monthly!F3-monthly!H3",
  "A4": "=monthly!A4",
  "B4": "=ROUND(monthly!H4/monthly!G4,4)",
  "C4": "=monthly!F4-monthly!H4",
  "D4": "=monthly!G4+monthly!F4-monthly!H4",
  "A5": "=monthly!A5",
  "B5": "=ROUND(monthly!H5/monthly!G5,4)",
  "C5": "=monthly!F5-monthly!H5",
  "D5": "=monthly!G5+monthly!F5-monthly!H5",
  "A6": "=monthly!A6",
  "B6": "=ROUND(monthly!H6/monthly!G6,4)",
  "C6": "=monthly!F6-monthly!H6",
  "D6": "=monthly!G6+monthly!F6-monthly!H6",
  "A7": "=monthly!A7",
  "B7": "=ROUND(monthly!H7/monthly!G7,4)",
  "C7": "=monthly!F7-monthly!H7",
  "D7": "=monthly!G7+monthly!F7-monthly!H7",
  "A8": "=monthly!A8",
  "B8": "=ROUND(monthly!H8/monthly!G8,4)",
  "C8": "=monthly!F8-monthly!H8",
  "D8": "=monthly!G8+monthly!F8-monthly!H8",
  "A9": "=monthly!A9",
  "B9": "=ROUND(monthly!H9/monthly!G9,4)",
  "C9": "=monthly!F9-monthly!H9",
  "D9": "=monthly!G9+monthly!F9-monthly!H9",
  "A10": "=monthly!A10",
  "B10": "=ROUND(monthly!H10/monthly!G10,4)",
  "C10": "=monthly!F10-monthly!H10",
  "D10": "=monthly!G10+monthly!F10-monthly!H10",
  "A11": "=monthly!A11",
  "B11": "=ROUND(monthly!H11/monthly!G11,4)",
  "C11": "=monthly!F11-monthly!H11",
  "D11": "=monthly!G11+monthly!F11-monthly!H11",
  "A12": "=monthly!A12",
  "B12": "=ROUND(monthly!H12/monthly!G12,4)",
  "C12": "=monthly!F12-monthly!H12",
  "D12": "=monthly!G12+monthly!F12-monthly!H12",
  "A13": "=monthly!A13",
  "B13": "=ROUND(monthly!H13/monthly!G13,4)",
  "C13": "=monthly!F13-monthly!H13",
  "D13": "=monthly!G13+monthly!F13-monthly!H13"
}
```

## Common mistakes

- Divides by the customers at the END of the month -> churn rate is measured on the customers at the start
- Computes churned − new -> a growing base must show a positive net change
- Adds the churned subscribers -> they left, subtract them

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
