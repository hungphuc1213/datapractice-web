# All Latte Drinks Except Decaf

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. Latte Day is coming. The team needs every drink whose name contains the word **latte** in any letter case, except decaf drinks.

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

- `item_name` contains `latte`, **case-insensitive** (`'Caffe Latte'`, `'MATCHA LATTE'`, `'latte macchiato'` all match).
- Exclude names that contain `decaf` (case-insensitive).
- Return `item_id`, `item_name`, `category`, `price`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `item_id` | Item ID |
| 2 | `item_name` | Name exactly as stored |
| 3 | `category` | Category |
| 4 | `price` | Price |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (6/6 rows)

| item_id | item_name | category | price |
|---|---|---|---|
| 1 | Caffe Latte | Espresso | 4.1 |
| 4 | Pumpkin Spice Latte | Seasonal | 6.5 |
| 6 | Gingerbread Latte | Seasonal | 6.5 |
| 10 | Cherry Blossom Latte | Seasonal | 6.9 |
| 14 | CHERRY BLOSSOM LATTE | Seasonal | 5.35 |
| 17 | chai latte | Tea | 3.15 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
