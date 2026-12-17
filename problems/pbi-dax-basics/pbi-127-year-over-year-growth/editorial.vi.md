## Hướng dẫn giải

Ở cấp năm, `SAMEPERIODLASTYEAR` lùi cả năm. Năm 2024 không có năm trước trong bảng Date nên dòng đó để trống và visual ẩn nó đi.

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

- Chia cho doanh thu năm nay
