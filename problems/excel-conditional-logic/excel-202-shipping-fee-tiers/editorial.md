## Approach

1. `IFS(test1, value1, test2, value2, …)` returns the value of the **first** TRUE test, so put the strongest rule first.
2. `=IFS(orders!C2>=settings!$A$2,0,orders!E2<=5,2.5,TRUE,4.5)`: `TRUE` as the last test is the 'else'.
3. Fill down to row 13 with `=orders!A2` beside it.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFS(orders!C2>=settings!$A$2,0,orders!E2<=5,2.5,TRUE,4.5)",
  "A3": "=orders!A3",
  "B3": "=IFS(orders!C3>=settings!$A$2,0,orders!E3<=5,2.5,TRUE,4.5)",
  "A4": "=orders!A4",
  "B4": "=IFS(orders!C4>=settings!$A$2,0,orders!E4<=5,2.5,TRUE,4.5)",
  "A5": "=orders!A5",
  "B5": "=IFS(orders!C5>=settings!$A$2,0,orders!E5<=5,2.5,TRUE,4.5)",
  "A6": "=orders!A6",
  "B6": "=IFS(orders!C6>=settings!$A$2,0,orders!E6<=5,2.5,TRUE,4.5)",
  "A7": "=orders!A7",
  "B7": "=IFS(orders!C7>=settings!$A$2,0,orders!E7<=5,2.5,TRUE,4.5)",
  "A8": "=orders!A8",
  "B8": "=IFS(orders!C8>=settings!$A$2,0,orders!E8<=5,2.5,TRUE,4.5)",
  "A9": "=orders!A9",
  "B9": "=IFS(orders!C9>=settings!$A$2,0,orders!E9<=5,2.5,TRUE,4.5)",
  "A10": "=orders!A10",
  "B10": "=IFS(orders!C10>=settings!$A$2,0,orders!E10<=5,2.5,TRUE,4.5)",
  "A11": "=orders!A11",
  "B11": "=IFS(orders!C11>=settings!$A$2,0,orders!E11<=5,2.5,TRUE,4.5)",
  "A12": "=orders!A12",
  "B12": "=IFS(orders!C12>=settings!$A$2,0,orders!E12<=5,2.5,TRUE,4.5)",
  "A13": "=orders!A13",
  "B13": "=IFS(orders!C13>=settings!$A$2,0,orders!E13<=5,2.5,TRUE,4.5)"
}
```

## Common mistakes

- Tests the distance before the free-shipping rule -> a big basket close by gets charged 2.5
- Uses < 5 -> an address exactly 5 km away is still in the near zone
- Has no final TRUE branch -> far, small orders match no test and show #N/A

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
