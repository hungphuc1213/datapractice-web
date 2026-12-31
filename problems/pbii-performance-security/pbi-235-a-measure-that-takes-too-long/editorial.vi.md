## Hướng dẫn giải

Có hàng nghìn đơn nhưng chỉ vài trăm khách. Cột tính mức trung bình một lần cho mỗi khách, rồi `RELATED` đọc lại cho từng đơn. Cái giá phải trả: cột tốn bộ nhớ và **không** đổi theo slicer. Ở bài này thế là đúng ý, vì mức trung bình tính trên mọi năm. Cột chỉ có hai giá trị khác nhau cũng nén rất tốt. Trong Power BI Desktop, View > Performance Analyzer cho biết mỗi visual mất bao lâu, trước và sau khi sửa.

## Lời giải mẫu

```dax
dim_customer[average_order] =
CALCULATE ( AVERAGE ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )

fact_orders[order_size] =
IF (
    fact_orders[sales_amount] > 2 * RELATED ( dim_customer[average_order] ),
    "Large",
    "Normal"
)

Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )

Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)
```

## Lỗi hay gặp

- Thiếu CALCULATE: cột chứa mức trung bình của cả công ty
- Mức trung bình tính cả đơn hủy và đơn trả
