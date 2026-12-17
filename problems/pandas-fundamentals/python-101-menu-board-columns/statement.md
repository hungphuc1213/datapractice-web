# Select Columns for the Menu Board

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. The design team is printing a new menu board and only needs three columns with friendlier names.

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

- Return **every** menu item (no filtering).
- Keep only `item_name`, `category` and `price`, renamed as in the Output table.
- Keep values as they are.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `name` | `item_name` |
| 2 | `section` | `category` |
| 3 | `price_usd` | `price` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (18/18 rows)

| name | section | price_usd |
|---|---|---|
| Caffe Latte | Espresso | 4.1 |
| DECAF LATTE | Espresso | 4.6 |
| Chocolate Cookie | Bakery | 2.9 |
| Pumpkin Spice Latte | Seasonal | 6.5 |
| Americano | Espresso | 4.5 |
| Gingerbread Latte | Seasonal | 6.5 |
| Banana Bread | Bakery | 3.5 |
| Nitro Cold Brew | Cold Brew | 5.4 |
| Peppermint Mocha | Seasonal | 7.2 |
| Cherry Blossom Latte | Seasonal | 6.9 |
| Almond Croissant | Bakery | 3.75 |
| Ham Cheese Toastie | Bakery | 4.85 |
| Mango Tea Frappe | Seasonal | 4.85 |
| CHERRY BLOSSOM LATTE | Seasonal | 5.35 |
| Mango Tea Frappe | Seasonal | 5.2 |
| Jasmine Green Tea | Tea | 3.75 |
| chai latte | Tea | 3.15 |
| Lemon Ginger Tea | Tea | 4.75 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
