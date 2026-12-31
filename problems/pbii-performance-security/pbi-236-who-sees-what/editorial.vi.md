## Hướng dẫn giải

`VALUES ( user_access[region] )` trả về mọi vùng của người đó, và `TREATAS` biến danh sách này thành bộ lọc trên `dim_customer`. `SELECTEDVALUE` chỉ đúng với người có đúng một vùng, những người khác sẽ bị để trống. Trong Power BI Desktop, quy tắc được viết ở Modeling > Manage roles, dùng `USERPRINCIPALNAME ()` để lấy người đang đăng nhập. Hãy so kết quả của **View as** với bảng này trước khi publish.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Visible Revenue = CALCULATE ( [Revenue], TREATAS ( VALUES ( user_access[region] ), dim_customer[region] ) )

Visible Share % = DIVIDE ( [Visible Revenue], [Revenue] )
```

## Lỗi hay gặp

- SELECTEDVALUE: người có từ hai vùng trở lên không thấy gì
- Danh sách không lọc gì: ai cũng thấy cả công ty
