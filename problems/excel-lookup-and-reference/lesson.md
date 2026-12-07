# Lookup & Reference

Transactional tables store **codes** (customer_id, product_code); names, prices and rates live in reference tables. A lookup fetches the value that goes with a code. Four tools cover almost every case.

## 1. VLOOKUP

```text
=VLOOKUP(key, table, column_number, FALSE)
=VLOOKUP(orders!B2, customers!$A$2:$D$13, 2, FALSE)
```

- The key is searched in the **first column** of the table; the result comes from column *n* of the same row.
- **FALSE = exact match.** Without it (or with TRUE) VLOOKUP assumes the first column is sorted and may return a neighbour.
- The table must be absolute (`$A$2:$D$13`), otherwise it slides when you fill down.
- It cannot return a column to the left of the key, and `column_number` breaks if someone inserts a column.

## 2. XLOOKUP

![How XLOOKUP finds a value](/lessons/excel-lookup-and-reference/xlookup.svg)

```text
=XLOOKUP(key, lookup_range, return_range, [if_not_found], [match_mode], [search_mode])
=XLOOKUP(orders!C2, products!$A$2:$A$11, products!$B$2:$B$11, "Discontinued")
```

| Argument | Values |
|---|---|
| `if_not_found` | what to show instead of `#N/A` |
| `match_mode` | `0` exact (default), `-1` exact or next smaller, `1` exact or next larger, `2` wildcards |
| `search_mode` | `1` from the top (default), `-1` from the bottom (**last** match) |

Exact by default, returns any column (left or right), and keeps working when columns move.

## 3. INDEX + MATCH

```text
=MATCH(key, range, 0)             position of the key (1, 2, 3…)
=INDEX(range, position)           value at a position
=INDEX(customers!$A$2:$A$13, MATCH(tickets!B2, customers!$B$2:$B$13, 0))
```

The two ranges must **start on the same row**: `MATCH(…, B1:B13, 0)` with `INDEX(A2:A13, …)` is one row off.

Two-way lookup (row and column):

```text
=INDEX(rates!$B$2:$D$5, MATCH(zone, rates!$A$2:$A$5, 0), MATCH(band, rates!$B$1:$D$1, 0))
```

## 4. Approximate match for tiers

For brackets (quantity discounts, tax bands, grades) the key is usually **between** two thresholds. Sort the thresholds ascending, start with the smallest possible value, and use an approximate match: it returns the **largest threshold <= key**.

![Approximate match for tier tables](/lessons/excel-lookup-and-reference/approximate-tiers.svg)

```text
=VLOOKUP(orders!D2, qty_discounts!$A$2:$B$5, 2, TRUE)
=XLOOKUP(orders!D2, qty_discounts!$A$2:$A$5, qty_discounts!$B$2:$B$5, , -1)
```

## 5. Missing keys: IFNA vs IFERROR

```text
=IFNA(XLOOKUP(code, codes, prices), 0)
```

`IFNA` replaces only "not found". `IFERROR` would also hide a typo in a sheet name or a wrong range. In XLOOKUP, prefer the `if_not_found` argument.

## 6. Wildcards and nested lookups

```text
=XLOOKUP("*"&settings!$A$2&"*", names, codes, "Not found", 2)       name contains the keyword
=XLOOKUP(XLOOKUP(cid, customers_id, customers_segment), segments, rates)   two steps
```

## 7. Which one?

| Situation | Use |
|---|---|
| Exact key, return a column | XLOOKUP (or VLOOKUP …, FALSE) |
| Key column is to the right of the result | XLOOKUP or INDEX/MATCH |
| Row × column matrix | INDEX + 2 × MATCH |
| Brackets / tiers | approximate match on sorted thresholds |
| Latest record of a key | XLOOKUP with search_mode -1 (data sorted by date) |
