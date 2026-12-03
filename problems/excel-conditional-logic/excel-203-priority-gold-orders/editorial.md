## Approach

1. `AND(test1, test2)` is TRUE only when every test is TRUE: `AND(orders!B2="Gold",orders!C2>=settings!$B$2)`.
2. Use it as the test of an IF: `=IF(AND(…),"Priority","Normal")`. Text comparison is not case-sensitive in Excel.
3. Fill down to row 13.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(AND(orders!B2=\"Gold\",orders!C2>=settings!$B$2),\"Priority\",\"Normal\")",
  "A3": "=orders!A3",
  "B3": "=IF(AND(orders!B3=\"Gold\",orders!C3>=settings!$B$2),\"Priority\",\"Normal\")",
  "A4": "=orders!A4",
  "B4": "=IF(AND(orders!B4=\"Gold\",orders!C4>=settings!$B$2),\"Priority\",\"Normal\")",
  "A5": "=orders!A5",
  "B5": "=IF(AND(orders!B5=\"Gold\",orders!C5>=settings!$B$2),\"Priority\",\"Normal\")",
  "A6": "=orders!A6",
  "B6": "=IF(AND(orders!B6=\"Gold\",orders!C6>=settings!$B$2),\"Priority\",\"Normal\")",
  "A7": "=orders!A7",
  "B7": "=IF(AND(orders!B7=\"Gold\",orders!C7>=settings!$B$2),\"Priority\",\"Normal\")",
  "A8": "=orders!A8",
  "B8": "=IF(AND(orders!B8=\"Gold\",orders!C8>=settings!$B$2),\"Priority\",\"Normal\")",
  "A9": "=orders!A9",
  "B9": "=IF(AND(orders!B9=\"Gold\",orders!C9>=settings!$B$2),\"Priority\",\"Normal\")",
  "A10": "=orders!A10",
  "B10": "=IF(AND(orders!B10=\"Gold\",orders!C10>=settings!$B$2),\"Priority\",\"Normal\")",
  "A11": "=orders!A11",
  "B11": "=IF(AND(orders!B11=\"Gold\",orders!C11>=settings!$B$2),\"Priority\",\"Normal\")",
  "A12": "=orders!A12",
  "B12": "=IF(AND(orders!B12=\"Gold\",orders!C12>=settings!$B$2),\"Priority\",\"Normal\")",
  "A13": "=orders!A13",
  "B13": "=IF(AND(orders!B13=\"Gold\",orders!C13>=settings!$B$2),\"Priority\",\"Normal\")"
}
```

## Common mistakes

- Uses OR -> every Gold order and every big order would be Priority; both conditions are required
- Uses > -> a Gold basket exactly at big_order_min is a big order
- Writes settings!B2 without $ -> below row 2 the threshold is an empty cell and every Gold order passes

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
