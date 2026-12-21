# Hiệu năng & viết SQL sạch

Trên bảng vài nghìn dòng, query nào cũng chạy nhanh. Trên bảng vài trăm triệu dòng ở công ty thật, một query viết ẩu có thể chạy hàng chục phút, tốn tiền (BigQuery, Snowflake tính phí theo lượng dữ liệu quét) và làm chậm cả hệ thống. Bài này giúp bạn hiểu PostgreSQL chạy query thế nào và viết SQL vừa nhanh vừa dễ đọc.

## 1. Database làm gì với câu query của bạn

1. **Parse**: kiểm tra cú pháp.
2. **Plan**: optimizer cân nhắc nhiều cách thực hiện (quét cả bảng hay dùng index, JOIN theo kiểu nào, thứ tự JOIN ra sao) và chọn cách có **chi phí ước tính** thấp nhất, dựa trên thống kê của bảng.
3. **Execute**: chạy theo kế hoạch đã chọn.

Bạn viết **cái gì**, optimizer quyết định **cách nào**. Nhưng cách bạn viết vẫn có thể giúp hoặc cản optimizer.

## 2. EXPLAIN và EXPLAIN ANALYZE

```sql
EXPLAIN
SELECT * FROM orders WHERE customer_id = 42;
```

```
Index Scan using ix_orders_customer on orders  (cost=0.43..12.50 rows=9 width=64)
  Index Cond: (customer_id = 42)
```

- `EXPLAIN` in ra kế hoạch và chi phí **ước tính**, không chạy query.
- `EXPLAIN ANALYZE` chạy thật và in thêm thời gian, số dòng **thực tế**.
- Đọc từ trong ra ngoài (node thụt sâu nhất chạy trước). Các node hay gặp: `Seq Scan` (quét cả bảng), `Index Scan` / `Index Only Scan`, `Hash Join`, `Nested Loop`, `Merge Join`, `Sort`, `HashAggregate`.
- Khi `rows` ước tính lệch xa `rows` thực tế, optimizer đang hiểu sai dữ liệu và dễ chọn kế hoạch tệ.

## 3. Index

**Index** giống mục lục cuối sách: thay vì đọc cả cuốn, database tra mục lục để nhảy tới đúng trang. Index B-tree (mặc định) giúp các điều kiện `=`, `<`, `>`, `BETWEEN`, `LIKE 'abc%'` (PostgreSQL cần collation `C` hoặc `text_pattern_ops`) và `ORDER BY` trên cột được đánh index.

Cái giá: index chiếm dung lượng và làm chậm INSERT / UPDATE. Index đáng giá khi điều kiện lọc giữ lại **một phần nhỏ** của bảng; lấy 60% bảng thì quét cả bảng còn nhanh hơn.

Là Data Analyst bạn thường không tự tạo index, nhưng cần biết cột nào có index (thường là khóa chính, khóa ngoại, cột ngày) để viết điều kiện tận dụng được.

## 4. Điều kiện lọc dùng được index (sargable)

Bọc cột trong hàm làm index trên cột đó vô dụng:

| Không dùng được index | Viết lại |
|---|---|
| `WHERE DATE(ordered_at) = '2026-03-14'` | `WHERE ordered_at >= '2026-03-14' AND ordered_at < '2026-03-15'` |
| `WHERE EXTRACT(YEAR FROM order_date) = 2025` | `WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01'` |
| `WHERE amount * 1.1 > 1000000` | `WHERE amount > 1000000 / 1.1` |
| `WHERE LOWER(email) = 'a@x.com'` | lưu sẵn email viết thường, hoặc tạo index trên `LOWER(email)` |
| `WHERE name LIKE '%an'` | không có cách sửa đơn giản: `%` ở đầu luôn phải quét |

Nguyên tắc: để **cột trần** ở một vế, đưa phép tính sang vế hằng số.

## 5. Đọc ít dữ liệu hơn

- **Không `SELECT *`** trong query dùng lâu dài: chỉ lấy cột cần. Với kho dữ liệu dạng cột (BigQuery, Snowflake), số cột quyết định chi phí.
- **Lọc sớm**: điều kiện trong WHERE trước khi JOIN và GROUP BY giảm số dòng phải xử lý.
- **Tổng hợp trước khi JOIN** bảng lớn: JOIN 1.000 dòng tổng hợp nhanh hơn JOIN 10 triệu dòng thô, và tránh fan-out.
- **Dùng `LIMIT` khi khám phá dữ liệu**, nhưng nhớ `LIMIT` không làm query rẻ hơn nếu phía trước có `ORDER BY` trên cả bảng.
- **`EXISTS` thay `IN (subquery lớn)`** khi chỉ cần biết "có hay không"; với `NOT IN`, một giá trị NULL trong subquery làm kết quả rỗng, `NOT EXISTS` an toàn hơn.
- **`UNION ALL` thay `UNION`** khi biết chắc không trùng: UNION phải sắp xếp hoặc băm để bỏ trùng.
- **`COUNT(DISTINCT …)` tốn kém** trên bảng lớn; chỉ dùng khi thật sự cần đếm không trùng.

## 6. Viết SQL dễ đọc

Query được đọc nhiều hơn được viết. Một quy ước đơn giản:

```sql
WITH completed AS (            -- 1. mỗi CTE một bước, tên nói rõ nội dung
    SELECT order_id, customer_id, order_date
    FROM orders
    WHERE status = 'completed'
),
revenue_per_customer AS (
    SELECT c.customer_id,
           SUM(oi.quantity * p.unit_price) AS revenue
    FROM completed c
    JOIN order_items oi ON oi.order_id = c.order_id     -- 2. alias ngắn, nhất quán
    JOIN products p     ON p.product_id = oi.product_id
    GROUP BY c.customer_id                              -- 3. GROUP BY bằng tên cột
)
SELECT customer_id, revenue
FROM revenue_per_customer
ORDER BY revenue DESC;
```

- Từ khóa viết HOA, tên cột/bảng viết thường dạng `snake_case`.
- Mỗi cột một dòng khi danh sách dài; căn thẳng `AS`.
- CTE thay cho subquery lồng nhiều tầng: đọc từ trên xuống như các bước.
- Ghi chú `--` cho quy tắc nghiệp vụ không hiển nhiên ("chỉ tính đơn completed").
- Luôn ghi rõ alias bảng trước tên cột khi có JOIN.

## 7. Tự review trước khi gửi

1. Grain của kết quả đúng chưa? Có dòng trùng không (`COUNT(*)` so với `COUNT(DISTINCT khóa)`)?
2. JOIN có làm mất dòng (INNER thay vì LEFT) hoặc nhân dòng (fan-out) không?
3. NULL được xử lý đúng chưa (COALESCE, NULLIF, `IS NULL`)?
4. Lọc thời gian dùng khoảng nửa mở chưa?
5. Tổng có khớp với một con số tham chiếu đáng tin không?
6. Query có đọc dữ liệu thừa không (SELECT *, thiếu điều kiện thời gian)?

## Checklist

- Dùng `EXPLAIN` / `EXPLAIN ANALYZE` khi query chậm.
- Để cột trần trong điều kiện lọc để index được dùng.
- Chọn cột cần dùng, lọc sớm, tổng hợp trước khi JOIN.
- `UNION ALL`, `NOT EXISTS` khi phù hợp.
- CTE có tên rõ ràng, định dạng nhất quán, ghi chú quy tắc nghiệp vụ.
