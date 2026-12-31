## Hướng dẫn giải

Bảng này không lọc đơn hàng nào. Nó chỉ mang lựa chọn của người xem, và `SELECTEDVALUE` đọc lựa chọn đó. Đối số thứ hai là câu trả lời khi có nhiều chỉ số được chọn, hoặc chưa chọn gì. Thiếu nó, biểu đồ sẽ trống khi vừa mở trang. Trong Power BI Desktop, **field parameter** làm được việc này mà không cần viết DAX và giữ đúng định dạng số của từng measure.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )

Average Order Value = DIVIDE ( [Revenue], [Orders] )

Selected Metric =
SWITCH (
    SELECTEDVALUE ( metric_list[metric_name], "Revenue" ),
    "Revenue", [Revenue],
    "Orders", [Orders],
    "Average Order Value", [Average Order Value]
)
```

## Lỗi hay gặp

- Thiếu giá trị mặc định: dòng Total để trống
- Đếm đơn ở mọi trạng thái
