# Price With Tax and Price per 100 kcal

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. Finance wants two new columns to compare items: the price including the 8% sales tax and how much 100 kcal costs.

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

- `price_with_tax` = `price * 1.08`, rounded to **2 decimals**.
- `price_per_100kcal` = `price / calories * 100`, rounded to **2 decimals**. When `calories` is missing **or 0**, the value must be **missing (NaN)** (no division by zero).
- Return every item with `item_id`, `item_name`, `price`, `price_with_tax`, `price_per_100kcal`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `item_id` | Item ID |
| 2 | `item_name` | Item name |
| 3 | `price` | Price |
| 4 | `price_with_tax` | Price * 1.08, 2 decimals |
| 5 | `price_per_100kcal` | Price per 100 kcal, 2 decimals, NaN when calories is missing or 0 |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (18/18 rows)

| item_id | item_name | price | price_with_tax | price_per_100kcal |
|---|---|---|---|---|
| 1 | Caffe Latte | 4.1 | 4.43 | 2.16 |
| 2 | DECAF LATTE | 4.6 | 4.97 | NaN |
| 3 | Chocolate Cookie | 2.9 | 3.13 | NaN |
| 4 | Pumpkin Spice Latte | 6.5 | 7.02 | 1.59 |
| 5 | Americano | 4.5 | 4.86 | 30 |
| 6 | Gingerbread Latte | 6.5 | 7.02 | 1.44 |
| 7 | Banana Bread | 3.5 | 3.78 | 0.88 |
| 8 | Nitro Cold Brew | 5.4 | 5.83 | NaN |
| 9 | Peppermint Mocha | 7.2 | 7.78 | 1.38 |
| 10 | Cherry Blossom Latte | 6.9 | 7.45 | 2.3 |
| 11 | Almond Croissant | 3.75 | 4.05 | 0.8 |
| 12 | Ham Cheese Toastie | 4.85 | 5.24 | 97 |
| 13 | Mango Tea Frappe | 4.85 | 5.24 | 0.88 |
| 14 | CHERRY BLOSSOM LATTE | 5.35 | 5.78 | 1.08 |
| 15 | Mango Tea Frappe | 5.2 | 5.62 | 0.95 |
| 16 | Jasmine Green Tea | 3.75 | 4.05 | 1.21 |
| 17 | chai latte | 3.15 | 3.4 | 1.97 |
| 18 | Lemon Ginger Tea | 4.75 | 5.13 | 1.22 |

## Notes

- `inf` (infinity) is not a valid answer: the grader expects NaN where the ratio is undefined.
- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
