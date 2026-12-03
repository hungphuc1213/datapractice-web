## Approach

1. `UNIQUE(sales!B2:B21)` returns each distinct value once, in order of first appearance, and **spills** down.
2. `SORT(array)` sorts any array, including the result of another function.
3. Type `=SORT(UNIQUE(sales!B2:B21))` in A2 only. The blue border shows the spill range.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SORT(UNIQUE(sales!B2:B21))"
}
```

## Common mistakes

- Sorts the column without UNIQUE -> every event appears once per order
- Uses sales!B1:B21 -> the header 'event' becomes one of the events
- Does not sort -> UNIQUE keeps the order of first appearance; the list must be A→Z

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
