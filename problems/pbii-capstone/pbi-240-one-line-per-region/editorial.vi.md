## Hướng dẫn giải

Từng phần đều là kiến thức đã học: `TREATAS` cho chỉ tiêu, so sánh công bằng với năm trước, khách đã rời đi, và `SUMX` để dòng Total bằng tổng các dòng. Không có `SUMX`, phần dư của miền Bắc bị trừ vào phần thiếu của miền Trung, và 13,8 triệu còn thiếu gần như biến mất. `SWITCH` xét từ trên xuống, nên vùng không có chỉ tiêu phải đứng đầu. Tỷ lệ ở dòng Total để trống, vì con số 3,4% của cả công ty sẽ che mất việc miền Trung cần tới 14,8%. Mức 10% là giả định, không phải kết quả tính ra: hãy ghi nó ngay trên trang, cạnh bảng này.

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

Lost Revenue =
SUMX (
    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) ),
    [Revenue LY to Date]
)

Gap to Target =
SUMX (
    VALUES ( dim_customer[region] ),
    IF (
        NOT ISBLANK ( [Target to Date] ),
        MAX ( [Target to Date] - [Revenue], 0 )
    )
)

Win-back Needed % =
IF (
    HASONEVALUE ( dim_customer[region] ) && NOT ISBLANK ( [Gap to Target] ),
    DIVIDE ( [Gap to Target], [Lost Revenue] )
)

Recommendation =
IF (
    HASONEVALUE ( dim_customer[region] ),
    SWITCH (
        TRUE (),
        ISBLANK ( [Target to Date] ), "Assign a region",
        [Gap to Target] = 0, "Stay on plan",
        [Win-back Needed %] <= 0.1, "Win back customers",
        "Win back and find new customers"
    )
)
```

## Lỗi hay gặp

- Dòng Total lấy phần dư của vùng này trừ vào phần thiếu của vùng khác
- Unknown không có chỉ tiêu nhưng lại được khuyên giữ kế hoạch
- Dòng Total cũng có khuyến nghị riêng
