## Hướng dẫn giải

Slicer là bộ lọc của trang: measure nào cũng thấy chúng. `ALL` bên trong một measure gỡ một bộ lọc chỉ cho measure đó, nhờ vậy một card vẫn hiện "mọi category" trong khi trang đang lọc Fashion.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

All Categories =
CALCULATE ( [Total Revenue], ALL ( dim_product[category] ) )

Category Share = DIVIDE ( [Total Revenue], [All Categories] )
```

## Lỗi hay gặp

- ALL trên cả bảng sản phẩm và bảng Date
