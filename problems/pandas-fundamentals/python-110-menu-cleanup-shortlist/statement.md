# Menu Clean-Up Shortlist

> Topic: **pandas Basics: Select, Filter & Sort** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **BrewHaven**, a (fictional) chain of four coffee shops. The `menu_items` table is the menu and `orders` holds one row per ordered item. The menu is getting long. The product team reviews regular (non-seasonal) items that are heavy, or bakery items whose calories are still unknown.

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

- Only items with `is_seasonal == False`.
- `reason = 'High calories'` when `calories > 400`.
- `reason = 'Unknown calories'` when `calories` is missing **and** `category == 'Bakery'`.
- Items matching neither rule are not returned.
- Return `item_id`, `item_name`, `category`, `calories`, `reason`, sorted by `reason` A→Z, then `price` from high to low, then `item_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `item_id` | Item ID |
| 2 | `item_name` | Item name |
| 3 | `category` | Category |
| 4 | `calories` | Calories (NaN when unknown) |
| 5 | `reason` | 'High calories' / 'Unknown calories' |

**Sorting:** `reason` ascending, `price` descending, `item_id` ascending. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| item_id | item_name | category | calories | reason |
|---|---|---|---|---|
| 11 | Almond Croissant | Bakery | 470 | High calories |
| 3 | Chocolate Cookie | Bakery | NaN | Unknown calories |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
