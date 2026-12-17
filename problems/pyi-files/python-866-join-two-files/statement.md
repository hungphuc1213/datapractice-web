# Join Two Files

> Topic: **Working with CSV & JSON Files** · Difficulty: **hard** · Exercise: **Write the function** · Language: **Python**

## Task

Orders come from a CSV export, restaurant details from a JSON file. Combine them like a SQL LEFT JOIN.

## Function

```python
def join_files(orders_csv, restaurants_json):
    ...
```

## Arguments

- **`orders_csv`**: a single value (str): orders.csv content
- **`restaurants_json`**: a single value (str): restaurants.json: {id: {name, city}}

## Requirements

- For each order: `{order_id, restaurant_name, city, amount}` with amount = qty × price.
- A restaurant missing from the JSON → name and city `None` (the order is kept).

## Return

A list of dicts.

## Example (Test case 1)

```python
orders_csv = ('order_id,restaurant,dish,qty,price\n'
 'F0001,R04,pho bo,1,55000\n'
 'F0002,R01,pho bo,1,75000\n'
 'F0003,R01,che thai,4,40000\n'
 'F0004,R05,bun cha,2,20000\n'
 'F0005,R03,goi cuon,1,30000\n'
 'F0006,R03,banh mi,4,35000')
restaurants_json = ('{"R01": {"name": "Pho 24h", "city": "HCM"}, "R02": {"name": "Banh Mi Co", "city": "HCM"}, '
 '"R03": {"name": "Bun Cha Ha", "city": "HN"}, "R05": {"name": "Lau Nuong", "city": "DN"}, '
 '"R06": {"name": "Che Ngon", "city": "HN"}}')

>>> join_files(orders_csv, restaurants_json)
[{'order_id': 'F0001', 'restaurant_name': None, 'city': None, 'amount': 55000},
 {'order_id': 'F0002', 'restaurant_name': 'Pho 24h', 'city': 'HCM', 'amount': 75000},
 {'order_id': 'F0003', 'restaurant_name': 'Pho 24h', 'city': 'HCM', 'amount': 160000},
 {'order_id': 'F0004', 'restaurant_name': 'Lau Nuong', 'city': 'DN', 'amount': 40000},
 {'order_id': 'F0005', 'restaurant_name': 'Bun Cha Ha', 'city': 'HN', 'amount': 30000},
 {'order_id': 'F0006', 'restaurant_name': 'Bun Cha Ha', 'city': 'HN', 'amount': 140000}]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
