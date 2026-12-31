## Hướng dẫn giải

`TOPN` trả về một bảng gồm năm tên sản phẩm, và `CALCULATE` dùng bảng đó làm bộ lọc. Việc xếp hạng diễn ra trong filter context hiện tại, nên mỗi vùng có năm sản phẩm riêng. Nếu muốn mọi vùng dùng chung top 5 của cả công ty, bạn phải gỡ bộ lọc vùng trong lúc xếp hạng.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Top 5 Revenue =
CALCULATE (
    [Revenue],
    TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue], DESC )
)

Top 5 Share % = DIVIDE ( [Top 5 Revenue], [Revenue] )
```

## Lỗi hay gặp

- Lấy nhầm năm sản phẩm bán kém nhất
- Vùng nào cũng dùng top 5 của cả công ty
