## Hướng dẫn giải

`ALL` gỡ mọi bộ lọc trên cột, kể cả slicer. `ALLSELECTED` gỡ bộ lọc do dòng tạo ra và giữ lại bộ lọc của slicer. Cả hai đều có ích: `ALL` trả lời "tỷ trọng trong toàn công ty", `ALLSELECTED` trả lời "tỷ trọng trong phần tôi đang xem". Hãy ghi rõ trên tiêu đề bạn đang hiện loại nào.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Share of Selection % =
DIVIDE (
    [Revenue],
    CALCULATE ( [Revenue], ALLSELECTED ( dim_product[category] ) )
)
```

## Lỗi hay gặp

- ALL bỏ qua slicer: tỷ trọng tính trên cả năm ngành
- Bộ lọc của dòng vẫn còn: ô nào cũng 100%
