## Hướng dẫn giải

Ở dòng Electronics, tử số bị lọc theo Electronics; `ALL ( dim_product )` gỡ các bộ lọc về sản phẩm, nên mẫu số là doanh thu của mọi category. Các dòng cộng lại bằng 100%.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

Revenue % of Total =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )
```

## Lỗi hay gặp

- Thiếu ALL: dòng nào cũng 100%
