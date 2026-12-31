## Hướng dẫn giải

`SUMX` nhân trên từng dòng rồi mới cộng. Nếu nhân các tổng với nhau, `SUM ( quantity ) * SUM ( unit_price )`, bạn đang lấy số lượng của đơn này nhân với giá của đơn khác. Bên trong `SUMX` không gọi measure nào nên không có context transition: chỉ row context là đủ.

## Lời giải mẫu

```dax
Simple Avg Discount % = AVERAGE ( fact_orders[discount_pct] ) / 100

Weighted Discount % =
VAR Gross =
    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )
VAR Discount =
    SUMX (
        fact_orders,
        fact_orders[quantity] * fact_orders[unit_price] * fact_orders[discount_pct] / 100
    )
RETURN
    DIVIDE ( Discount, Gross )
```

## Lỗi hay gặp

- Nhân các tổng với nhau thay vì nhân trên từng dòng
