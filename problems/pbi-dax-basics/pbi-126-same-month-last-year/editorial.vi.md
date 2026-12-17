## Hướng dẫn giải

`SAMEPERIODLASTYEAR` lùi các ngày của ô về một năm: dòng tháng 6/2025 hiện doanh thu tháng 6/2024.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue LY =
CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
```

## Lỗi hay gặp

- Lùi một tháng thay vì một năm
