## Hướng dẫn giải

Remove Duplicates so sánh các cột đang chọn. Chọn tất cả các cột thì chỉ xóa các dòng giống hệt nhau. Nếu chọn hai cột trước rồi mới xóa trùng, hai đơn khác nhau nhưng trùng id và status cũng bị gộp làm một.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "remove_duplicates",
      "columns": []
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "status"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Chưa xóa dòng trùng
