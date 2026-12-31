## Hướng dẫn giải

Tử số và mẫu số của một tỷ lệ phải cùng phạm vi. `SUMX` đi qua từng vùng và chỉ cộng doanh thu của vùng có chỉ tiêu, nên dòng Total so ba vùng với chỉ tiêu của đúng ba vùng đó. Kết quả giảm từ 100,9% xuống 99,9%: chênh rất ít, nhưng "đạt" đã thành "chưa đạt". Chỉ tiêu được cắt ở ngày có đơn cuối cùng cũng vì lý do này. Nếu lấy sáu tháng doanh thu chia cho mười hai tháng chỉ tiêu, bạn sẽ chỉ thấy khoảng 40%.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Target to Date =
VAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        SUM ( fact_target[target_amount] ),
        TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] ),
        FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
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

Achievement % =
VAR RevenueWithTarget =
    SUMX (
        VALUES ( dim_customer[region] ),
        IF ( NOT ISBLANK ( [Target to Date] ), [Revenue] )
    )
RETURN
    DIVIDE ( RevenueWithTarget, [Target to Date] )

Growth % = DIVIDE ( [Revenue] - [Revenue LY to Date], [Revenue LY to Date] )
```

## Lỗi hay gặp

- Dòng Total tính cả doanh thu của vùng không có chỉ tiêu
- Lấy sáu tháng doanh thu so với chỉ tiêu cả năm
- Tăng trưởng so với cả năm 2025
