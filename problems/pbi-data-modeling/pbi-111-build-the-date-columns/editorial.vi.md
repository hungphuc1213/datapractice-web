## Hướng dẫn giải

Calculated column được viết `table[cột] = công thức` và tính một lần cho từng dòng của bảng (row context). `&` nối text: `"Q" & 2` cho ra `Q2`. Sau đó visual nhóm được theo các cột mới.

## Lời giải mẫu

```dax
dim_date[year] = YEAR ( dim_date[date] )

dim_date[quarter] = "Q" & QUARTER ( dim_date[date] )

Total Revenue = SUM ( fact_orders[sales_amount] )
```

## Lỗi hay gặp

- Cột quarter thiếu chữ Q
