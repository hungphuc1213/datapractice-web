## Approach

1. Write each KPI as 'what ÷ out of what': conversion = orders out of visitors.
2. `=ROUND(monthly!C2/monthly!B2,4)` and `=ROUND(monthly!D2/monthly!C2,2)`.
3. Format B as a percentage: 0.0237 displays as 2.37%. Fill A2:C2 down to row 13.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=monthly!A2",
  "B2": "=ROUND(monthly!C2/monthly!B2,4)",
  "C2": "=ROUND(monthly!D2/monthly!C2,2)",
  "A3": "=monthly!A3",
  "B3": "=ROUND(monthly!C3/monthly!B3,4)",
  "C3": "=ROUND(monthly!D3/monthly!C3,2)",
  "A4": "=monthly!A4",
  "B4": "=ROUND(monthly!C4/monthly!B4,4)",
  "C4": "=ROUND(monthly!D4/monthly!C4,2)",
  "A5": "=monthly!A5",
  "B5": "=ROUND(monthly!C5/monthly!B5,4)",
  "C5": "=ROUND(monthly!D5/monthly!C5,2)",
  "A6": "=monthly!A6",
  "B6": "=ROUND(monthly!C6/monthly!B6,4)",
  "C6": "=ROUND(monthly!D6/monthly!C6,2)",
  "A7": "=monthly!A7",
  "B7": "=ROUND(monthly!C7/monthly!B7,4)",
  "C7": "=ROUND(monthly!D7/monthly!C7,2)",
  "A8": "=monthly!A8",
  "B8": "=ROUND(monthly!C8/monthly!B8,4)",
  "C8": "=ROUND(monthly!D8/monthly!C8,2)",
  "A9": "=monthly!A9",
  "B9": "=ROUND(monthly!C9/monthly!B9,4)",
  "C9": "=ROUND(monthly!D9/monthly!C9,2)",
  "A10": "=monthly!A10",
  "B10": "=ROUND(monthly!C10/monthly!B10,4)",
  "C10": "=ROUND(monthly!D10/monthly!C10,2)",
  "A11": "=monthly!A11",
  "B11": "=ROUND(monthly!C11/monthly!B11,4)",
  "C11": "=ROUND(monthly!D11/monthly!C11,2)",
  "A12": "=monthly!A12",
  "B12": "=ROUND(monthly!C12/monthly!B12,4)",
  "C12": "=ROUND(monthly!D12/monthly!C12,2)",
  "A13": "=monthly!A13",
  "B13": "=ROUND(monthly!C13/monthly!B13,4)",
  "C13": "=ROUND(monthly!D13/monthly!C13,2)"
}
```

## Common mistakes

- Divides visitors by orders -> conversion is the share of visitors who order (orders ÷ visitors)
- Divides revenue by visitors -> that is revenue per visitor; AOV divides by orders
- Rounds the conversion to 2 decimals -> a rate of 2.37% (0.0237) needs 4 decimals

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
