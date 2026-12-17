# Top 3 Most Expensive Items (With Ties)

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. For a *premium picks* banner the team wants the 3 most expensive items. If other items cost exactly the same as the item in 3rd place, they go on the banner too.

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

- Sort the items by price from high to low and take the **first 3 items**; also keep every other item whose price **equals the price of the 3rd item** (`nlargest(3, 'price', keep='all')`).
- Items count one by one: two items sharing the top price take places 1 and 2 (this is not '3 distinct prices').
- Return `item_id`, `item_name`, `price`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `item_id` | Item ID |
| 2 | `item_name` | Item name |
| 3 | `price` | Price |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (4/4 rows)

| item_id | item_name | price |
|---|---|---|
| 9 | Peppermint Mocha | 7.2 |
| 10 | Cherry Blossom Latte | 6.9 |
| 4 | Pumpkin Spice Latte | 6.5 |
| 6 | Gingerbread Latte | 6.5 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
