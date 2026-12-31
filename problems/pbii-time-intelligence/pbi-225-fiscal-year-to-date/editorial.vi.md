## Hướng dẫn giải

Đối số thứ hai của `DATESYTD` là ngày **cuối cùng** của năm tài chính, viết theo dạng tháng-ngày. Vì vậy tháng 1/2025 gồm từ tháng 7 đến tháng 1, và con số tính lại từ đầu vào tháng 7. `TOTALYTD ( [Revenue], dim_date[date], "06-30" )` cho cùng kết quả.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Revenue FYTD =
CALCULATE ( [Revenue], DATESYTD ( dim_date[date], "06-30" ) )
```

## Lỗi hay gặp

- Tính theo năm dương lịch: lũy kế quay về 0 vào tháng 1
