## Hướng dẫn giải

`AVERAGE` chia tổng của cột cho số giá trị không trống trong các dòng của ô.

## Lời giải mẫu

```dax
Avg Quantity = AVERAGE ( fact_orders[quantity] )
```

## Lỗi hay gặp

- Lấy MAX thay vì trung bình
