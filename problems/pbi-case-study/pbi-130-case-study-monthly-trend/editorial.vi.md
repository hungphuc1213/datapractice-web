## Hướng dẫn giải

Đưa số tháng lên trục để các tháng đúng thứ tự. Ba measure chính là các measure của chủ đề 4: case study dùng lại chúng trên một trang.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue LY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )

Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )
```

## Lỗi hay gặp

- Tăng trưởng tính mọi status
