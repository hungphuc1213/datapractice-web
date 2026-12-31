## Hướng dẫn giải

Nhãn lọc được bảng bridge, nhưng bộ lọc dừng ở đó, không đi ngược lên `dim_customer`. Đưa bridge vào làm bộ lọc của `CALCULATE` sẽ mang danh sách khách đang thấy sang bảng đơn hàng. `CROSSFILTER ( bridge_customer_tag[customer_id], dim_customer[customer_id], BOTH )` cho cùng kết quả trên từng dòng. Các tỷ lệ không cộng thành 100%, và như vậy là đúng: khách có hai nhãn được tính ở cả hai.

## Lời giải mẫu

```dax
Revenue =
CALCULATE (
    SUM ( fact_orders[sales_amount] ),
    fact_orders[status] = "Completed"
)

Tagged Revenue = CALCULATE ( [Revenue], bridge_customer_tag )

Tag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )
```

## Lỗi hay gặp

- Nhãn không lọc được đơn hàng: dòng nào cũng 100%
