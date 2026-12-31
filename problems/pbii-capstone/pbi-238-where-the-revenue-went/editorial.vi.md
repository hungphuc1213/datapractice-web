## Hướng dẫn giải

`FILTER` đi qua từng khách và gọi cả hai measure cho mỗi khách, nhờ context transition. Khách ở lại thật ra chi **nhiều hơn** một chút (+10,9 triệu). Doanh thu giảm là do khách rời đi: −408,0 triệu, trong khi khách mới chỉ bù được 321,2 triệu. Lời khuyên vì thế đổi hẳn, từ "giảm giá" sang "kéo khách quay lại". `Kept` được tính là phần còn lại nên ba phần luôn cộng đúng bằng tổng. Hãy dùng `VALUES ( dim_customer[customer_id] )`, đừng dùng `VALUES ( fact_orders[customer_id] )`: bảng sau chỉ biết những khách có đơn trong năm 2026, nên phần lớn khách đã rời đi sẽ bị sót.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue LY to Date =
VAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        [Revenue],
        SAMEPERIODLASTYEAR (
            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
        )
    )

Change = [Revenue] - [Revenue LY to Date]

Lost =
-SUMX (
    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) ),
    [Revenue LY to Date]
)

Gained =
SUMX (
    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue LY to Date] ) ),
    [Revenue]
)

Kept = [Change] - [Lost] - [Gained]
```

## Lỗi hay gặp

- fact_orders chỉ biết khách có đơn trong năm 2026: sót phần lớn khách đã rời đi
- So với cả năm 2025: quá nhiều khách bị coi là đã rời đi
- Lost là số dương nên các phần cộng lại không khớp
