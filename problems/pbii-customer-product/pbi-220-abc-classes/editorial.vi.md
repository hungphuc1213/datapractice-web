## Hướng dẫn giải

`ADDCOLUMNS` dựng một bảng nhỏ trong bộ nhớ: 60 sản phẩm kèm doanh thu. `ThisRevenue` giữ giá trị của dòng hiện tại, còn `FILTER` giữ lại các sản phẩm bán bằng hoặc nhiều hơn. Thiếu `ALL` thì bảng đó chỉ có một sản phẩm và dòng nào cũng ra 100%. Trong `SWITCH ( TRUE (), … )`, điều kiện đúng đầu tiên được chọn, nên hãy viết các mốc từ thấp đến cao.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Cumulative % =
VAR ThisRevenue = [Revenue]
VAR Products =
    ADDCOLUMNS ( ALL ( dim_product[product_name] ), "@Revenue", [Revenue] )
RETURN
    DIVIDE (
        SUMX ( FILTER ( Products, [@Revenue] >= ThisRevenue ), [@Revenue] ),
        SUMX ( Products, [@Revenue] )
    )

Class =
SWITCH (
    TRUE (),
    [Cumulative %] <= 0.8, "A",
    [Cumulative %] <= 0.95, "B",
    "C"
)
```

## Lỗi hay gặp

- Thiếu ALL: sản phẩm nào cũng là 100% của chính nó và rơi vào nhóm C
- Cộng dồn từ dưới lên: sản phẩm bán kém nhất thành nhóm A
