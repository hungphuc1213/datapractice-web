## Approach

1. Build the three parts in separate columns; each one is easy to check.
2. `MAX(0, …)` sets the floor of the LGD.
3. Multiply the three parts and round once.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=loans!A2",
  "B2": "=loans!C2+settings!$A$2*(loans!B2-loans!C2)",
  "C2": "=ROUND(MAX(0,1-loans!E2*(1-settings!$B$2)/B2),4)",
  "D2": "=ROUND(loans!D2*C2*B2,2)",
  "A3": "=loans!A3",
  "B3": "=loans!C3+settings!$A$2*(loans!B3-loans!C3)",
  "C3": "=ROUND(MAX(0,1-loans!E3*(1-settings!$B$2)/B3),4)",
  "D3": "=ROUND(loans!D3*C3*B3,2)",
  "A4": "=loans!A4",
  "B4": "=loans!C4+settings!$A$2*(loans!B4-loans!C4)",
  "C4": "=ROUND(MAX(0,1-loans!E4*(1-settings!$B$2)/B4),4)",
  "D4": "=ROUND(loans!D4*C4*B4,2)",
  "A5": "=loans!A5",
  "B5": "=loans!C5+settings!$A$2*(loans!B5-loans!C5)",
  "C5": "=ROUND(MAX(0,1-loans!E5*(1-settings!$B$2)/B5),4)",
  "D5": "=ROUND(loans!D5*C5*B5,2)",
  "A6": "=loans!A6",
  "B6": "=loans!C6+settings!$A$2*(loans!B6-loans!C6)",
  "C6": "=ROUND(MAX(0,1-loans!E6*(1-settings!$B$2)/B6),4)",
  "D6": "=ROUND(loans!D6*C6*B6,2)",
  "A7": "=loans!A7",
  "B7": "=loans!C7+settings!$A$2*(loans!B7-loans!C7)",
  "C7": "=ROUND(MAX(0,1-loans!E7*(1-settings!$B$2)/B7),4)",
  "D7": "=ROUND(loans!D7*C7*B7,2)",
  "A8": "=loans!A8",
  "B8": "=loans!C8+settings!$A$2*(loans!B8-loans!C8)",
  "C8": "=ROUND(MAX(0,1-loans!E8*(1-settings!$B$2)/B8),4)",
  "D8": "=ROUND(loans!D8*C8*B8,2)",
  "A9": "=loans!A9",
  "B9": "=loans!C9+settings!$A$2*(loans!B9-loans!C9)",
  "C9": "=ROUND(MAX(0,1-loans!E9*(1-settings!$B$2)/B9),4)",
  "D9": "=ROUND(loans!D9*C9*B9,2)"
}
```

## Common mistakes

- Uses only the drawn amount -> customers in trouble use the rest of their limit first
- Has no floor at 0 -> an over-secured loan gets a negative loss, as if a default earned money
- Takes the full market value of the collateral -> a forced sale brings less

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
