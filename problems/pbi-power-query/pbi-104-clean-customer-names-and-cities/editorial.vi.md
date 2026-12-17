## Hướng dẫn giải

Mỗi cách viết một bước **Replace Values**, bước nào cũng bật *Match entire cell contents*: nếu không, chữ `HCM` nằm trong `TP HCM` cũng bị thay, thành `TP Ho Chi Minh City`. Sau đó thêm một Replace Values với *find* = `null`.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "customers_raw"
    },
    {
      "op": "trim",
      "columns": [
        "full_name"
      ]
    },
    {
      "op": "capitalize_each_word",
      "columns": [
        "full_name"
      ]
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "HCM",
      "replace_with": "Ho Chi Minh City",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "TP HCM",
      "replace_with": "Ho Chi Minh City",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "Ho Chi Minh",
      "replace_with": "Ho Chi Minh City",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "Hanoi",
      "replace_with": "Ha Noi",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "HN",
      "replace_with": "Ha Noi",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "Danang",
      "replace_with": "Da Nang",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": null,
      "replace_with": "Unknown"
    },
    {
      "op": "choose_columns",
      "columns": [
        "customer_id",
        "full_name",
        "city"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Không bật Match entire cell contents: TP HCM thành TP Ho Chi Minh City
- Tên chỉ Trim, chưa Capitalize Each Word
