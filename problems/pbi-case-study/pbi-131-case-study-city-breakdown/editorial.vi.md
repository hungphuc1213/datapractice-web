## Hướng dẫn giải

Bar chart sắp theo `[Revenue]` cho biết thành phố nào dẫn đầu; tỷ trọng giúp đọc khoảng cách. Ha Noi và Ho Chi Minh City khá sát nhau: hãy đọc giá trị, đừng nhìn độ dài cột.

## Lời giải mẫu

```dax
Total Revenue = SUM ( fact_orders[sales_amount] )

Revenue =
CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )

City % =
DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[city] ) ) )
```

## Lỗi hay gặp

- ALL trên region thay vì city
