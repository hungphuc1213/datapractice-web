## Hướng dẫn giải

Ở dòng tháng 6/2025, `TOTALYTD` thay tháng 6 bằng khoảng 1/1 → 30/6/2025. Time intelligence dùng cột ngày của bảng Date đã mark, `dim_date[date]`, không dùng `fact_orders[order_date]`.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue YTD = TOTALYTD ( [Revenue], dim_date[date] )
```

## Lỗi hay gặp

- YTD tính mọi status
