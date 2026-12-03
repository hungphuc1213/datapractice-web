## Approach

1. Step 1: `XLOOKUP(orders!B2,customers!$A$2:$A$13,customers!$D$2:$D$13)` returns the segment of the order's customer.
2. Step 2: use that result as the key of a second XLOOKUP in segment_rates.
3. `IFNA(…, 0)` replaces the #N/A of guest orders by 0 (but leaves other errors visible).

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFNA(XLOOKUP(XLOOKUP(orders!B2,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A3": "=orders!A3",
  "B3": "=IFNA(XLOOKUP(XLOOKUP(orders!B3,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A4": "=orders!A4",
  "B4": "=IFNA(XLOOKUP(XLOOKUP(orders!B4,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A5": "=orders!A5",
  "B5": "=IFNA(XLOOKUP(XLOOKUP(orders!B5,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A6": "=orders!A6",
  "B6": "=IFNA(XLOOKUP(XLOOKUP(orders!B6,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A7": "=orders!A7",
  "B7": "=IFNA(XLOOKUP(XLOOKUP(orders!B7,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A8": "=orders!A8",
  "B8": "=IFNA(XLOOKUP(XLOOKUP(orders!B8,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A9": "=orders!A9",
  "B9": "=IFNA(XLOOKUP(XLOOKUP(orders!B9,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A10": "=orders!A10",
  "B10": "=IFNA(XLOOKUP(XLOOKUP(orders!B10,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A11": "=orders!A11",
  "B11": "=IFNA(XLOOKUP(XLOOKUP(orders!B11,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A12": "=orders!A12",
  "B12": "=IFNA(XLOOKUP(XLOOKUP(orders!B12,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A13": "=orders!A13",
  "B13": "=IFNA(XLOOKUP(XLOOKUP(orders!B13,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A14": "=orders!A14",
  "B14": "=IFNA(XLOOKUP(XLOOKUP(orders!B14,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A15": "=orders!A15",
  "B15": "=IFNA(XLOOKUP(XLOOKUP(orders!B15,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A16": "=orders!A16",
  "B16": "=IFNA(XLOOKUP(XLOOKUP(orders!B16,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A17": "=orders!A17",
  "B17": "=IFNA(XLOOKUP(XLOOKUP(orders!B17,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A18": "=orders!A18",
  "B18": "=IFNA(XLOOKUP(XLOOKUP(orders!B18,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A19": "=orders!A19",
  "B19": "=IFNA(XLOOKUP(XLOOKUP(orders!B19,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A20": "=orders!A20",
  "B20": "=IFNA(XLOOKUP(XLOOKUP(orders!B20,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)",
  "A21": "=orders!A21",
  "B21": "=IFNA(XLOOKUP(XLOOKUP(orders!B21,customers!$A$2:$A$13,customers!$D$2:$D$13),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)"
}
```

## Common mistakes

- Looks the customer ID up directly in segment_rates -> that table is keyed by segment, find the customer's segment first
- Does not catch #N/A -> guest orders (customer not in the list) must get 0
- Returns the city in the first step -> the segment is customers!D

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
