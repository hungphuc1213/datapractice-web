# Sort the Menu for Printing

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. The printed menu lists sections alphabetically, the most expensive items first inside each section.

This problem only uses the `menu_items` table.

## Data

**`menu_items`**

| Column | Type | Description |
|---|---|---|
| `item_id` | int | Menu item ID (unique) |
| `item_name` | str | Name shown on the menu board (letter case varies) |
| `category` | str | `'Espresso'`, `'Tea'`, `'Cold Brew'`, `'Bakery'` or `'Seasonal'` |
| `size` | str | `'Small'`, `'Medium'`, `'Large'`, or `'One Size'` for food |
| `price` | float | Price in USD |
| `calories` | int | Calories; **missing (NaN)** when not measured yet |
| `is_seasonal` | bool | `True` for limited-time items |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(menu_items):
    ...
```

## Requirements

- Return every item with `item_id`, `category`, `item_name`, `price`.
- Sort by `category` A→Z, then `price` from high to low, then `item_id` ascending (tie-breaker).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `item_id` | Item ID |
| 2 | `category` | Category |
| 3 | `item_name` | Item name |
| 4 | `price` | Price |

**Sorting:** `category` ascending, `price` descending, `item_id` ascending. **Row order is checked.**

## Example output on the sample data (18/18 rows)

| item_id | category | item_name | price |
|---|---|---|---|
| 12 | Bakery | Ham Cheese Toastie | 4.85 |
| 11 | Bakery | Almond Croissant | 3.75 |
| 7 | Bakery | Banana Bread | 3.5 |
| 3 | Bakery | Chocolate Cookie | 2.9 |
| 8 | Cold Brew | Nitro Cold Brew | 5.4 |
| 2 | Espresso | DECAF LATTE | 4.6 |
| 5 | Espresso | Americano | 4.5 |
| 1 | Espresso | Caffe Latte | 4.1 |
| 9 | Seasonal | Peppermint Mocha | 7.2 |
| 10 | Seasonal | Cherry Blossom Latte | 6.9 |
| 4 | Seasonal | Pumpkin Spice Latte | 6.5 |
| 6 | Seasonal | Gingerbread Latte | 6.5 |
| 14 | Seasonal | CHERRY BLOSSOM LATTE | 5.35 |
| 15 | Seasonal | Mango Tea Frappe | 5.2 |
| 13 | Seasonal | Mango Tea Frappe | 4.85 |
| 18 | Tea | Lemon Ginger Tea | 4.75 |
| 16 | Tea | Jasmine Green Tea | 3.75 |
| 17 | Tea | chai latte | 3.15 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
