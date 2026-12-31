## Hướng dẫn giải

`SAMEPERIODLASTYEAR` dời tháng trên dòng về trước một năm, rồi `[Revenue 12M]` tự dựng khoảng 12 tháng từ vị trí mới. Đó là lý do nên tái sử dụng measure: nó luôn tính từ bộ lọc mà nó nhận được. Khoảng ngày được tính từ ngày đầu tháng. Nếu lùi 12 tháng từ ngày cuối 28/2/2025 thì ngày 29/2/2024 sẽ lọt vào. Từ tháng 7, `Now` để trống và `IF` giúp tăng trưởng không hiện −100%.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue 12M =
IF (
    NOT ISBLANK ( [Revenue] ),
    CALCULATE (
        [Revenue],
        DATESBETWEEN ( dim_date[date], EDATE ( MIN ( dim_date[date] ), -11 ), MAX ( dim_date[date] ) )
    )
)

Revenue 12M Growth % =
VAR Now = [Revenue 12M]
VAR YearBefore =
    CALCULATE ( [Revenue 12M], SAMEPERIODLASTYEAR ( dim_date[date] ) )
RETURN
    IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - YearBefore, YearBefore ) )
```

## Lỗi hay gặp

- Tính lũy kế từ đầu năm thay vì 12 tháng
- So với tháng liền trước thay vì với năm trước
