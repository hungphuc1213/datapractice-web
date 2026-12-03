## Approach

1. `=ROUND(monthly!E2/monthly!F2,2)` and `=ROUND(monthly!D2/monthly!E2,2)`.
2. Both thresholds live in `settings`, referenced with `$`.
3. `=IF(AND(B2<=settings!$B$2,C2>=settings!$C$2),"Scale","Fix")`; fill A2:D2 down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=monthly!A2",
  "B2": "=ROUND(monthly!E2/monthly!F2,2)",
  "C2": "=ROUND(monthly!D2/monthly!E2,2)",
  "D2": "=IF(AND(B2<=settings!$B$2,C2>=settings!$C$2),\"Scale\",\"Fix\")",
  "A3": "=monthly!A3",
  "B3": "=ROUND(monthly!E3/monthly!F3,2)",
  "C3": "=ROUND(monthly!D3/monthly!E3,2)",
  "D3": "=IF(AND(B3<=settings!$B$2,C3>=settings!$C$2),\"Scale\",\"Fix\")",
  "A4": "=monthly!A4",
  "B4": "=ROUND(monthly!E4/monthly!F4,2)",
  "C4": "=ROUND(monthly!D4/monthly!E4,2)",
  "D4": "=IF(AND(B4<=settings!$B$2,C4>=settings!$C$2),\"Scale\",\"Fix\")",
  "A5": "=monthly!A5",
  "B5": "=ROUND(monthly!E5/monthly!F5,2)",
  "C5": "=ROUND(monthly!D5/monthly!E5,2)",
  "D5": "=IF(AND(B5<=settings!$B$2,C5>=settings!$C$2),\"Scale\",\"Fix\")",
  "A6": "=monthly!A6",
  "B6": "=ROUND(monthly!E6/monthly!F6,2)",
  "C6": "=ROUND(monthly!D6/monthly!E6,2)",
  "D6": "=IF(AND(B6<=settings!$B$2,C6>=settings!$C$2),\"Scale\",\"Fix\")",
  "A7": "=monthly!A7",
  "B7": "=ROUND(monthly!E7/monthly!F7,2)",
  "C7": "=ROUND(monthly!D7/monthly!E7,2)",
  "D7": "=IF(AND(B7<=settings!$B$2,C7>=settings!$C$2),\"Scale\",\"Fix\")",
  "A8": "=monthly!A8",
  "B8": "=ROUND(monthly!E8/monthly!F8,2)",
  "C8": "=ROUND(monthly!D8/monthly!E8,2)",
  "D8": "=IF(AND(B8<=settings!$B$2,C8>=settings!$C$2),\"Scale\",\"Fix\")",
  "A9": "=monthly!A9",
  "B9": "=ROUND(monthly!E9/monthly!F9,2)",
  "C9": "=ROUND(monthly!D9/monthly!E9,2)",
  "D9": "=IF(AND(B9<=settings!$B$2,C9>=settings!$C$2),\"Scale\",\"Fix\")",
  "A10": "=monthly!A10",
  "B10": "=ROUND(monthly!E10/monthly!F10,2)",
  "C10": "=ROUND(monthly!D10/monthly!E10,2)",
  "D10": "=IF(AND(B10<=settings!$B$2,C10>=settings!$C$2),\"Scale\",\"Fix\")",
  "A11": "=monthly!A11",
  "B11": "=ROUND(monthly!E11/monthly!F11,2)",
  "C11": "=ROUND(monthly!D11/monthly!E11,2)",
  "D11": "=IF(AND(B11<=settings!$B$2,C11>=settings!$C$2),\"Scale\",\"Fix\")",
  "A12": "=monthly!A12",
  "B12": "=ROUND(monthly!E12/monthly!F12,2)",
  "C12": "=ROUND(monthly!D12/monthly!E12,2)",
  "D12": "=IF(AND(B12<=settings!$B$2,C12>=settings!$C$2),\"Scale\",\"Fix\")",
  "A13": "=monthly!A13",
  "B13": "=ROUND(monthly!E13/monthly!F13,2)",
  "C13": "=ROUND(monthly!D13/monthly!E13,2)",
  "D13": "=IF(AND(B13<=settings!$B$2,C13>=settings!$C$2),\"Scale\",\"Fix\")"
}
```

## Common mistakes

- Divides the cost by orders -> CAC is the cost per NEW customer
- Divides the cost by the revenue -> ROAS is revenue earned per USD spent
- Uses OR -> scaling needs BOTH a cheap acquisition and a good return

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
