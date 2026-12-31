## Hướng dẫn giải

Trước hết tìm ngày cuối cùng có dữ liệu. `ALL ( fact_orders )` giúp ngày này giống nhau ở mọi kênh. Sau đó cắt các ngày đang thấy ở mốc này rồi mới dời phần còn lại về một năm trước. Nhờ vậy phép so sánh là tháng 1–6 với tháng 1–6, và bạn tách được kênh đang tăng với kênh giảm thật.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue LY to Date =
VAR LastOrder =
    CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        [Revenue],
        SAMEPERIODLASTYEAR (
            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
        )
    )

YoY % = DIVIDE ( [Revenue] - [Revenue LY to Date], [Revenue LY to Date] )
```

## Lỗi hay gặp

- So sáu tháng với cả năm 2025
