## Hướng dẫn giải

Chọn cột cần giữ (`region`) rồi dùng **Unpivot Other Columns**. Chọn mười hai cột tháng rồi dùng **Unpivot Columns** cũng ra cùng bảng ở thời điểm này. Khác biệt nằm ở về sau: khi file có thêm cột mới, *Unpivot Other Columns* tự chuyển nó thành dòng, còn danh sách cố định thì để nó lại thành một cột thừa.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "targets_2026"
    },
    {
      "op": "unpivot_other_columns",
      "columns": [
        "region"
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
      "new_name": "target_amount"
    },
    {
      "op": "choose_columns",
      "columns": [
        "region",
        "month",
        "target_amount"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Chỉ unpivot sáu tháng đầu
