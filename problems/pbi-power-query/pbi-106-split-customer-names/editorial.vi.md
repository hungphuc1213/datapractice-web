## Hướng dẫn giải

Làm sạch trước khi tách: một dấu cách ở đầu sẽ cho ra họ rỗng. *Left-most delimiter* chỉ tách một lần, ở dấu cách đầu tiên; *each occurrence* sẽ ra ba cột và tách rời tên đệm.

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
      "op": "split_column",
      "column": "full_name",
      "delimiter": " ",
      "at": "left_most"
    },
    {
      "op": "rename_column",
      "column": "full_name.1",
      "new_name": "family_name"
    },
    {
      "op": "rename_column",
      "column": "full_name.2",
      "new_name": "other_names"
    },
    {
      "op": "choose_columns",
      "columns": [
        "customer_id",
        "family_name",
        "other_names"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Tách tại dấu cách bên phải nhất
