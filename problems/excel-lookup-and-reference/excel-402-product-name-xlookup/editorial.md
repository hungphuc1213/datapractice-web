## Approach

1. `XLOOKUP(key, lookup_range, return_range, if_not_found)` searches one column and returns the same row of another; exact match by default.
2. `=XLOOKUP(orders!C2,products!$A$2:$A$11,products!$B$2:$B$11,"Discontinued")`.
3. Fill down to row 21.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=XLOOKUP(orders!C2,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A3": "=orders!A3",
  "B3": "=XLOOKUP(orders!C3,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A4": "=orders!A4",
  "B4": "=XLOOKUP(orders!C4,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A5": "=orders!A5",
  "B5": "=XLOOKUP(orders!C5,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A6": "=orders!A6",
  "B6": "=XLOOKUP(orders!C6,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A7": "=orders!A7",
  "B7": "=XLOOKUP(orders!C7,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A8": "=orders!A8",
  "B8": "=XLOOKUP(orders!C8,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A9": "=orders!A9",
  "B9": "=XLOOKUP(orders!C9,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A10": "=orders!A10",
  "B10": "=XLOOKUP(orders!C10,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A11": "=orders!A11",
  "B11": "=XLOOKUP(orders!C11,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A12": "=orders!A12",
  "B12": "=XLOOKUP(orders!C12,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A13": "=orders!A13",
  "B13": "=XLOOKUP(orders!C13,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A14": "=orders!A14",
  "B14": "=XLOOKUP(orders!C14,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A15": "=orders!A15",
  "B15": "=XLOOKUP(orders!C15,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A16": "=orders!A16",
  "B16": "=XLOOKUP(orders!C16,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A17": "=orders!A17",
  "B17": "=XLOOKUP(orders!C17,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A18": "=orders!A18",
  "B18": "=XLOOKUP(orders!C18,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A19": "=orders!A19",
  "B19": "=XLOOKUP(orders!C19,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A20": "=orders!A20",
  "B20": "=XLOOKUP(orders!C20,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")",
  "A21": "=orders!A21",
  "B21": "=XLOOKUP(orders!C21,products!$A$2:$A$11,products!$B$2:$B$11,\"Discontinued\")"
}
```

## Common mistakes

- Returns the category column -> the name is products!B
- Has no 4th argument -> a discontinued code shows #N/A instead of "Discontinued"
- Uses relative ranges -> filled down they slide and miss the first products

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
