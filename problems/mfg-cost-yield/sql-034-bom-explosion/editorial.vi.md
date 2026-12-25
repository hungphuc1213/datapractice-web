## Hướng giải

1. Bắt đầu với số xe được đặt.
2. Mỗi vòng đệ quy thay một mục bằng các linh kiện của nó, số lượng × số lượng.
3. Cuối cùng giữ những mục không bao giờ là `parent` rồi cộng lại.

## Query tham khảo

```sql
WITH RECURSIVE x AS (
    SELECT product AS item, quantity::bigint AS qty FROM orders
    UNION ALL
    SELECT b.component, x.qty * b.quantity FROM x JOIN bom b ON b.parent = x.item
)
SELECT item AS component, SUM(qty)::bigint AS needed FROM x WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
```

## Lỗi thường gặp

- dừng sau hai cấp: thiếu linh kiện bên trong hub
- quên số lượng của cấp trên: chỉ tính nan hoa cho một bánh mỗi xe

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
