## Approach

1. `IFS` reads its tests from left to right and stops at the first TRUE one.
2. Order the tests: blank, then `>=5`, `>=4`, `>=3`, then `TRUE` for the rest: `=IFS(orders!F2="","No rating",orders!F2>=5,"Excellent",orders!F2>=4,"Good",orders!F2>=3,"Fair",TRUE,"Poor")`.
3. Fill down to row 13.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFS(orders!F2=\"\",\"No rating\",orders!F2>=5,\"Excellent\",orders!F2>=4,\"Good\",orders!F2>=3,\"Fair\",TRUE,\"Poor\")",
  "A3": "=orders!A3",
  "B3": "=IFS(orders!F3=\"\",\"No rating\",orders!F3>=5,\"Excellent\",orders!F3>=4,\"Good\",orders!F3>=3,\"Fair\",TRUE,\"Poor\")",
  "A4": "=orders!A4",
  "B4": "=IFS(orders!F4=\"\",\"No rating\",orders!F4>=5,\"Excellent\",orders!F4>=4,\"Good\",orders!F4>=3,\"Fair\",TRUE,\"Poor\")",
  "A5": "=orders!A5",
  "B5": "=IFS(orders!F5=\"\",\"No rating\",orders!F5>=5,\"Excellent\",orders!F5>=4,\"Good\",orders!F5>=3,\"Fair\",TRUE,\"Poor\")",
  "A6": "=orders!A6",
  "B6": "=IFS(orders!F6=\"\",\"No rating\",orders!F6>=5,\"Excellent\",orders!F6>=4,\"Good\",orders!F6>=3,\"Fair\",TRUE,\"Poor\")",
  "A7": "=orders!A7",
  "B7": "=IFS(orders!F7=\"\",\"No rating\",orders!F7>=5,\"Excellent\",orders!F7>=4,\"Good\",orders!F7>=3,\"Fair\",TRUE,\"Poor\")",
  "A8": "=orders!A8",
  "B8": "=IFS(orders!F8=\"\",\"No rating\",orders!F8>=5,\"Excellent\",orders!F8>=4,\"Good\",orders!F8>=3,\"Fair\",TRUE,\"Poor\")",
  "A9": "=orders!A9",
  "B9": "=IFS(orders!F9=\"\",\"No rating\",orders!F9>=5,\"Excellent\",orders!F9>=4,\"Good\",orders!F9>=3,\"Fair\",TRUE,\"Poor\")",
  "A10": "=orders!A10",
  "B10": "=IFS(orders!F10=\"\",\"No rating\",orders!F10>=5,\"Excellent\",orders!F10>=4,\"Good\",orders!F10>=3,\"Fair\",TRUE,\"Poor\")",
  "A11": "=orders!A11",
  "B11": "=IFS(orders!F11=\"\",\"No rating\",orders!F11>=5,\"Excellent\",orders!F11>=4,\"Good\",orders!F11>=3,\"Fair\",TRUE,\"Poor\")",
  "A12": "=orders!A12",
  "B12": "=IFS(orders!F12=\"\",\"No rating\",orders!F12>=5,\"Excellent\",orders!F12>=4,\"Good\",orders!F12>=3,\"Fair\",TRUE,\"Poor\")",
  "A13": "=orders!A13",
  "B13": "=IFS(orders!F13=\"\",\"No rating\",orders!F13>=5,\"Excellent\",orders!F13>=4,\"Good\",orders!F13>=3,\"Fair\",TRUE,\"Poor\")"
}
```

## Common mistakes

- Does not test the blank first -> an unrated order (blank = 0) is labelled "Poor"
- Tests >= 3 before >= 4 and >= 5 -> 4 and 5 stars stop at the first test and become "Fair"
- Has no final TRUE branch -> ratings 1 and 2 match nothing and show #N/A

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
