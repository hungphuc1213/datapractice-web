# Excel Essentials & Cell References

A spreadsheet is a grid of **cells**. Columns are letters (A, B, C…), rows are numbers (1, 2, 3…), so `B3` is column B, row 3. A **workbook** holds several **sheets**. In this course every input table is a sheet named after the table, with its header in row 1 and data from row 2. You answer on the `Answer` sheet by typing formulas into the **highlighted cells**.

Example sheet `products`:

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| **1** | product_id | product_name | category | unit_cost | unit_price | stock_qty |
| **2** | 101 | Dome Tent 2P | Shelter | 120.00 | 189.00 | 12 |
| **3** | 102 | Headlamp 300lm | Lighting | 18.50 | 34.90 | 40 |
| **4** | 103 | Water Filter | Water | 22.00 | 39.00 | 0 |

## 1. Formulas

A formula starts with `=`. Without it, the cell holds plain text or a number.

```text
=E2-D2              profit of one tent: 189.00 - 120.00 = 69
=E2*F2              revenue if every tent sells
=(E2-D2)/E2         margin: (189 - 120) / 189 = 0.365
```

Operators: `+ - * /`, `^` (power), `&` (join text). Excel calculates `^` first, then `*` and `/`, then `+` and `-`. Use **parentheses** to change the order: `=E2-D2/E2` is not the same as `=(E2-D2)/E2`.

## 2. Referencing another sheet

Put the sheet name and `!` before the cell: `=products!E2`. A **range** is two cells joined by `:` — `products!E2:E4` is three cells, `products!E:E` is the whole column (the header text is ignored by `SUM`).

## 3. Relative, absolute and mixed references

When you copy or **fill down** a formula, Excel shifts its references by the same number of rows and columns.

![Relative and absolute references when copying](/lessons/excel-essentials/references.svg)

| Reference | When filled down one row | When filled right one column |
|---|---|---|
| `A2` (relative) | `A3` | `B2` |
| `$A$2` (absolute) | `$A$2` | `$A$2` |
| `A$2` (row fixed) | `A$2` | `B$2` |
| `$A2` (column fixed) | `$A3` | `$A2` |

`$` freezes what follows it. Typical uses:

```text
=ROUND(products!E2*(1+settings!$A$2),2)     price with VAT: the rate cell never moves
=products!E2/SUM(products!$E$2:$E$11)       share of total: the total range never moves
=SUM(weekly_sales!$B$2:B2)                  running total: the start is fixed, the end moves
```

On the web sheet (as in Excel): type the formula in row 2, press Enter, select the cell again and drag the small square at its bottom-right corner (the **fill handle**) down to the last row. While typing a reference, **F4** cycles through `A2 → $A$2 → A$2 → $A2` in desktop Excel; on the web, type the `$` yourself.

## 4. Basic functions

| Function | What it does | Blank cells | Text cells |
|---|---|---|---|
| `SUM(range)` | adds the numbers | ignored | ignored |
| `AVERAGE(range)` | mean of the numbers | **ignored** (not counted as 0) | ignored |
| `MIN(range)`, `MAX(range)` | smallest / largest number | ignored | ignored |
| `COUNT(range)` | how many cells hold a number | not counted | not counted |
| `COUNTA(range)` | how many cells are not empty | not counted | **counted** |
| `ROUND(x, n)` | rounds to n decimals; `n = -3` rounds to thousands | | |
| `SUMPRODUCT(r1, r2)` | multiplies row by row, then adds | | |

```text
=SUM(weekly_sales!B2:B9)
=ROUND(AVERAGE(products!E2:E11),2)
=SUMPRODUCT(products!F2:F11,products!D2:D11)    inventory value = Σ qty × cost
=ROUND(B2*settings!$B$2,-3)                     1,234,567 -> 1,235,000
```

A **blank** cell is not 0: `AVERAGE` of {100, blank, 200} is 150, while `SUM(...)/3` gives 100.

## 5. Weighted vs simple average

The average cost of one unit in stock weighs each product by its quantity:

```text
=SUMPRODUCT(products!F2:F11,products!D2:D11)/SUM(products!F2:F11)
```

`AVERAGE(products!D2:D11)` treats a product with 1 unit like a product with 500 units, so it answers a different question.

## 6. Error values

| Error | Usual cause |
|---|---|
| `#DIV/0!` | division by 0 or by an empty cell |
| `#NAME?` | misspelled function name (`=SUMM(...)`) or text without quotes |
| `#REF!` | a reference pointing outside the sheet (e.g. copied above row 1) |
| `#VALUE!` | arithmetic on text (`="abc"*2`) |

![Common error values and their causes](/lessons/excel-essentials/error-values.svg)

## 7. How problems are graded here

- Only the highlighted cells of `Answer` can be edited; row 1 holds the column labels.
- The preview recalculates instantly on the Test case 1 data. **Run** recalculates on Test cases 1-3, **Submit** grades them.
- The 3 test cases have the same layout (same number of rows) but different values, so typed numbers fail: always reference cells.
- Test case *n* focuses on requirement *n* of the statement ("Rule checked") and its data is chosen to expose the usual mistake for it.
- Some problems list **required functions** (e.g. `SUMPRODUCT`): right numbers without them are not accepted.
- Numbers are compared with a tolerance of 0.000001: round only where the statement says so.
