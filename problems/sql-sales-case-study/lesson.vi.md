# Case study: báo cáo bán hàng

Chủ đề này không thêm cú pháp mới. Bạn dùng SELECT, WHERE, GROUP BY, JOIN và các hàm đã học để dựng một báo cáo bán hàng hoàn chỉnh cho GreenMart, một chuỗi siêu thị giả lập. Mục tiêu là luyện **quy trình**: đọc yêu cầu, hiểu dữ liệu, chọn grain, rồi mới viết query.

## 1. Bộ dữ liệu

```
customers (customer_id PK, full_name, city, segment)
products  (product_id PK, product_name, category, unit_price)
orders    (order_id PK, customer_id FK, order_date, channel, status)
order_items (order_id FK, product_id FK, quantity, discount_pct)
```

- Grain của `orders`: một đơn. Grain của `order_items`: một **dòng hàng** (một sản phẩm trong một đơn).
- Doanh thu không có sẵn: doanh thu một dòng = `quantity × unit_price × (100 − discount_pct) / 100`.
- Chỉ đơn `status = 'completed'` mới tính doanh thu.

## 2. Quy trình 5 bước

1. **Câu hỏi là gì?** Viết lại yêu cầu bằng lời của bạn: "doanh thu thuần theo danh mục, chỉ đơn hoàn thành".
2. **Grain của kết quả?** Mỗi dòng kết quả là một danh mục? một khách? một tháng × kênh?
3. **Cần bảng nào, nối qua cột nào?** Vẽ nhanh đường đi: order_items → orders (status) → products (giá, danh mục).
4. **Lọc gì, tính gì?** WHERE cho điều kiện dòng, GROUP BY theo grain kết quả, HAVING cho điều kiện trên nhóm.
5. **Kiểm tra.** So tổng doanh thu theo danh mục với tổng doanh thu chung; đếm số dòng; thử vài khách bằng tay.

## 3. Bẫy fan-out

Khi JOIN `orders` với `order_items`, mỗi đơn lặp lại theo số dòng hàng của nó:

| order_id | status | product_id | quantity |
|---|---|---|---|
| 101 | completed | 3 | 2 |
| 101 | completed | 7 | 1 |
| 102 | completed | 3 | 4 |

- `COUNT(*)` ra 3 (dòng hàng), không phải 2 (đơn). Đếm đơn bằng `COUNT(DISTINCT order_id)`.
- `AVG(doanh thu dòng)` là trung bình **mỗi dòng**. Giá trị đơn trung bình (AOV) = tổng doanh thu / số đơn.

## 4. Giữ lại cả những gì "không có"

Báo cáo thường cần cả khách chưa mua, thành phố chưa có đơn:

```sql
-- Tổng hợp trước, JOIN sau
WITH sales AS (
    SELECT o.customer_id, SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) AS revenue
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p     ON p.product_id = oi.product_id
    WHERE o.status = 'completed'
    GROUP BY o.customer_id
)
SELECT c.city, COUNT(*) AS customers, COUNT(s.customer_id) AS buyers,
       COALESCE(SUM(s.revenue), 0) AS revenue
FROM customers c
LEFT JOIN sales s ON s.customer_id = c.customer_id
GROUP BY c.city;
```

- CTE `sales` có grain một người mua, nên JOIN với `customers` không bị nhân dòng.
- `LEFT JOIN` giữ mọi khách; `COUNT(s.customer_id)` chỉ đếm người có mua.
- Điều kiện trên bảng bên phải của LEFT JOIN đặt trong `ON`, không đặt trong `WHERE`, nếu không LEFT JOIN thành INNER JOIN.

## 5. "Chưa mua" nghĩa là gì?

Khách "chưa có đơn hoàn thành" gồm cả hai nhóm: chưa từng đặt đơn, và chỉ có đơn bị hủy. Viết điều kiện theo đúng định nghĩa:

```sql
WHERE NOT EXISTS (
    SELECT 1 FROM orders x
    WHERE x.customer_id = c.customer_id AND x.status = 'completed'
)
```

## 6. Top N và đồng hạng

`ORDER BY revenue DESC, customer_id LIMIT 5`: cột phụ `customer_id` làm thứ tự duy nhất khi hai khách bằng doanh thu. GROUP BY theo **mã** khách, không theo tên: hai người có thể trùng tên.

## Checklist

- Ghi rõ grain của kết quả trước khi viết GROUP BY.
- Sau JOIN dòng hàng: `COUNT(DISTINCT order_id)` cho số đơn.
- Tổng hợp trong CTE rồi mới JOIN khi cần giữ "không có".
- Điều kiện của LEFT JOIN đặt trong `ON`.
- Đối chiếu tổng của báo cáo với tổng chung.
