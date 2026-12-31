## Hướng dẫn giải

**Left Anti** giữ những dòng của bảng thứ nhất không tìm thấy trong bảng thứ hai. Không có cột nào để expand, vì theo định nghĩa bảng kia không có giá trị cho các khách này. Kiểm tra bằng phép đếm: khách ngủ đông + khách có đơn = toàn bộ khách cá nhân.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "dim_customer"
    },
    {
      "op": "filter_rows",
      "column": "segment",
      "condition": "equals",
      "value": "Consumer"
    },
    {
      "op": "merge_queries",
      "table": "orders_2026_raw",
      "left_on": [
        "customer_id"
      ],
      "right_on": [
        "customer_id"
      ],
      "join_kind": "left_anti",
      "expand": [],
      "prefix": false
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

- Dùng Inner: ra đúng những khách đã mua
