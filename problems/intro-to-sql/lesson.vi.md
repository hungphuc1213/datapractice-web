# SQL cơ bản: SELECT & lọc dữ liệu

SQL (Structured Query Language) là ngôn ngữ truy vấn giúp analyst lấy dữ liệu từ database. Câu query mô tả **bạn muốn lấy gì**, không mô tả cách lấy; database tự quyết định cách thực hiện. Bài học này trình bày đủ kiến thức cho các bài tập trong chủ đề: `SELECT`, alias, `DISTINCT`, `WHERE` cùng các toán tử, `NULL`, `ORDER BY` và `LIMIT`.

Các ví dụ dưới đây dùng bảng nhỏ `products`:

| product_id | name | category | price | rating | stock | launched_at |
|---|---|---|---|---|---|---|
| 1 | Cat Tower | cat | 89.0 | 4.6 | 12 | 2021-03-15 |
| 2 | Dog Leash | dog | 15.5 | 4.1 | 0 | 2019-07-01 |
| 3 | Catnip Toy | cat | 4.0 | NULL | 150 | 2023-01-20 |
| 4 | Fish Food | fish | 7.5 | 3.9 | NULL | 2018-11-05 |
| 5 | Dog Bed | dog | 45.0 | 4.8 | 7 | 2022-12-31 |

## 1. SELECT và FROM: chọn cột

```sql
SELECT name, price
FROM products;
```

`SELECT *` trả về mọi cột: tiện khi khám phá dữ liệu, nhưng khi nộp bài hãy liệt kê đúng các cột đề yêu cầu, **theo đúng thứ tự**.

Bạn cũng có thể tạo cột tính toán (computed column):

```sql
SELECT name, price, price * 1.1 AS price_with_vat
FROM products;
```

## 2. Alias với AS

`AS` đặt tên mới cho cột (hoặc bảng) trong kết quả. Hệ thống chấm so sánh cả tên cột, nên hãy đặt alias đúng như đề yêu cầu.

```sql
SELECT p.name AS product_name, p.price AS unit_price
FROM products AS p;
```

- Alias của cột dùng được trong `ORDER BY`, nhưng **không** dùng được trong `WHERE` (WHERE chạy trước SELECT, xem mục 7).
- Chỉ cần dấu nháy kép khi alias có khoảng trắng hoặc ký tự đặc biệt: `AS "Unit Price"`.

## 3. DISTINCT: bỏ dòng trùng

`DISTINCT` áp dụng cho **toàn bộ tổ hợp cột** trong SELECT, không phải cho riêng một cột.

```sql
SELECT DISTINCT category FROM products;          -- cat, dog, fish
SELECT DISTINCT category, price FROM products;   -- các cặp (category, price) không trùng
```

`COUNT(DISTINCT category)` đếm số giá trị khác nhau (ở đây là 3).

## 4. WHERE: lọc dòng

![WHERE giữ các dòng thỏa điều kiện](/lessons/intro-to-sql/where-filter.svg)

```sql
SELECT name, price
FROM products
WHERE category = 'dog' AND price < 20;   -- Dog Leash
```

| Toán tử | Ví dụ | Ý nghĩa |
|---|---|---|
| `=`, `<>`, `<`, `>=` … | `price >= 10` | so sánh |
| `AND`, `OR`, `NOT` | `a AND (b OR c)` | kết hợp điều kiện |
| `IN (...)` | `category IN ('cat','fish')` | bằng một trong các giá trị |
| `BETWEEN x AND y` | `price BETWEEN 5 AND 50` | **bao gồm** cả hai đầu |
| `LIKE` | `name LIKE 'Cat%'` | `%` = chuỗi bất kỳ, `_` = đúng một ký tự |

**Bẫy thứ tự ưu tiên:** `AND` được tính trước `OR`.

```sql
-- Sai: nghĩa là  category = 'cat'  OR  (category = 'dog' AND price < 20)
WHERE category = 'cat' OR category = 'dog' AND price < 20
-- Đúng
WHERE (category = 'cat' OR category = 'dog') AND price < 20
```

**Bẫy LIKE:** `'Cat%'` khớp cả *Cat Tower* lẫn *Catnip Toy*. Nếu đề yêu cầu "tên bắt đầu bằng **từ** Cat", hãy đọc kỹ để biết *Catnip* có được tính hay không (có thể cần `'Cat %'`).

## 5. NULL: giá trị bị thiếu

`NULL` biểu thị giá trị không xác định (unknown). Mọi phép so sánh với NULL đều cho kết quả UNKNOWN, mà WHERE chỉ giữ các dòng có điều kiện TRUE, nên dòng đó bị loại.

```sql
WHERE rating = NULL      -- luôn không trả về dòng nào!
WHERE rating IS NULL     -- đúng: Catnip Toy
WHERE rating IS NOT NULL
```

- Nếu danh sách trong `NOT IN (...)` chứa NULL, kết quả sẽ là 0 dòng; khi lọc theo subquery, nên dùng `NOT EXISTS`.
- `COALESCE(stock, 0)` thay NULL bằng giá trị mặc định.
- "Thiếu rating **hoặc** stock": `WHERE rating IS NULL OR stock IS NULL` (Catnip Toy, Fish Food).

## 6. ORDER BY và LIMIT

```sql
SELECT name, rating
FROM products
WHERE rating IS NOT NULL
ORDER BY rating DESC, name ASC   -- bằng điểm thì xếp theo tên
LIMIT 3;
```

- Mặc định là `ASC`. Trong PostgreSQL, NULL nằm **cuối** khi ASC và **đầu** khi DESC; dùng `NULLS LAST` để kiểm soát.
- Không có `ORDER BY` thì thứ tự dòng không được đảm bảo. Dùng `LIMIT` mà thiếu `ORDER BY` thì các dòng trả về là tùy ý và không ổn định.
- Với câu hỏi dạng "Top N", hãy thêm tiêu chí phụ (tie-breaker) theo yêu cầu của đề để kết quả ổn định.

## 7. Thứ tự thực thi logic của query

Bạn viết `SELECT … FROM … WHERE … ORDER BY … LIMIT`, nhưng database xử lý theo thứ tự logic:

![Thứ tự viết và thứ tự thực thi logic của query](/lessons/intro-to-sql/logical-order.svg)

1. `FROM`: bảng nào
2. `WHERE`: giữ dòng nào
3. `SELECT`: tính cột và alias, rồi `DISTINCT`
4. `ORDER BY`: sắp xếp (thấy được alias)
5. `LIMIT`: cắt bớt

Đây là lý do alias dùng được trong ORDER BY nhưng không dùng được trong WHERE.

## 8. Tính toán đơn giản và ngày tháng

```sql
SELECT name,
       ROUND(price * 0.9, 2) AS sale_price,
       EXTRACT(YEAR FROM launched_at) AS launch_year
FROM products
WHERE launched_at BETWEEN '2018-01-01' AND '2022-12-31';
```

`BETWEEN` với ngày là bao gồm hai đầu. Với timestamp, `'2022-12-31'` được hiểu là 00:00 đầu ngày, nên hãy dùng `launched_at < '2023-01-01'` để lấy trọn ngày cuối.

## Checklist trước khi nộp bài

- Đúng cột, đúng tên, đúng thứ tự?
- Mọi điều kiện của đề đã nằm trong WHERE, có ngoặc quanh OR?
- NULL được xử lý bằng `IS NULL` / `IS NOT NULL`?
- Chỉ dùng `DISTINCT` khi đề yêu cầu dòng không trùng?
- Có `ORDER BY` + tiêu chí phụ khi kết quả cần sắp xếp hoặc giới hạn số dòng?
