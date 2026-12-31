## Hướng dẫn giải

Fill Down trước tiên, khi các dòng còn đúng thứ tự như bản in, vì chính thứ tự đó cho biết ô trống thuộc kho nào. Sau đó bỏ dòng tổng rồi unpivot. Ngành hàng mà kho không chứa có các ô trống, unpivot bỏ qua ô trống nên những dòng đó không xuất hiện trong kết quả.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "stock_report"
    },
    {
      "op": "fill_down",
      "columns": [
        "warehouse"
      ]
    },
    {
      "op": "filter_rows",
      "column": "category",
      "condition": "not_equals",
      "value": "Total"
    },
    {
      "op": "unpivot_other_columns",
      "columns": [
        "warehouse",
        "category"
      ]
    },
    {
      "op": "rename_column",
      "column": "Attribute",
      "new_name": "month"
    },
    {
      "op": "rename_column",
      "column": "Value",
      "new_name": "stock_units"
    },
    {
      "op": "choose_columns",
      "columns": [
        "warehouse",
        "category",
        "month",
        "stock_units"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Còn giữ dòng Total
- Thiếu Fill Down: phần lớn dòng bị trống tên kho
