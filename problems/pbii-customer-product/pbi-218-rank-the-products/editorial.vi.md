## Hướng dẫn giải

`RANKX` tính `[Revenue]` cho từng dòng của bảng ở đối số thứ nhất, rồi xem sản phẩm hiện tại đứng ở đâu. `VALUES ( dim_product[product_name] )` chỉ chứa đúng sản phẩm của dòng đang xét, nên sản phẩm nào cũng tự thi với chính mình. `ALL` đưa 59 sản phẩm còn lại trở về. Thứ tự mặc định là giảm dần nên giá trị cao nhất có hạng 1.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Product Rank = RANKX ( ALL ( dim_product[product_name] ), [Revenue] )
```

## Lỗi hay gặp

- VALUES chỉ có một sản phẩm: dòng nào cũng hạng 1
- Xếp tăng dần: sản phẩm bán kém nhất lại đứng hạng 1
