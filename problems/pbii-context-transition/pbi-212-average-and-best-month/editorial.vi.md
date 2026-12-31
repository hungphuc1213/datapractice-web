## Hướng dẫn giải

`VALUES ( dim_date[month] )` là một bảng mười hai dòng. Ở mỗi dòng, measure `[Revenue]` được tính cho đúng tháng đó: gọi measure bên trong iterator sẽ biến dòng hiện tại thành bộ lọc. `AVERAGE ( fact_orders[sales_amount] )` trả lời câu hỏi khác, đó là giá trị trung bình của một **đơn hàng**.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Avg Monthly Revenue = AVERAGEX ( VALUES ( dim_date[month] ), [Revenue] )

Best Month Revenue = MAXX ( VALUES ( dim_date[month] ), [Revenue] )
```

## Lỗi hay gặp

- Trung bình theo đơn thay vì theo tháng
