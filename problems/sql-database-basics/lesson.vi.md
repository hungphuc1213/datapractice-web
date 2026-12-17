# Database & SQL nhập môn

Trước khi viết câu SQL đầu tiên, bạn cần hiểu dữ liệu được lưu ở đâu và được tổ chức thế nào. Bài này giải thích database quan hệ, cách đọc một schema và cách bài tập trên web được chấm.

## 1. Database quan hệ là gì

**Database** là nơi lưu dữ liệu có tổ chức để nhiều người và nhiều ứng dụng cùng đọc, ghi an toàn. **Database quan hệ** (relational database) lưu dữ liệu thành các **bảng** liên kết với nhau. PostgreSQL, MySQL, SQL Server, BigQuery hay Snowflake đều dùng mô hình này.

**SQL** (Structured Query Language) là ngôn ngữ để hỏi database. Bạn mô tả **muốn lấy gì**, còn database tự quyết định **lấy bằng cách nào**.

## 2. Bảng, dòng và cột

Bảng `customers` của một cửa hàng:

| customer_id | full_name | city | signup_date |
|---|---|---|---|
| 1 | Nguyen An | Ha Noi | 2025-03-02 |
| 2 | Tran Binh | Da Nang | 2025-04-18 |
| 3 | Le Chi | Ha Noi | 2025-05-07 |

- Mỗi **dòng** (row, record) là một đối tượng: một khách hàng.
- Mỗi **cột** (column, field) là một thuộc tính có **kiểu dữ liệu** cố định: mọi giá trị của `signup_date` đều là ngày.
- **Grain** (độ chi tiết) của bảng là câu trả lời cho câu hỏi "mỗi dòng là một cái gì?". Bảng `customers` có grain là một khách; bảng `order_items` có grain là một dòng hàng trong đơn. Hiểu sai grain là nguồn gốc của rất nhiều con số sai.

## 3. Primary key và foreign key

- **Primary key** (khóa chính): cột (hoặc nhóm cột) xác định duy nhất mỗi dòng, không trùng và không NULL. Ví dụ `customers.customer_id`.
- **Foreign key** (khóa ngoại): cột trỏ tới khóa chính của bảng khác. Ví dụ `orders.customer_id` cho biết đơn thuộc về khách nào.

```
customers (customer_id PK) 1 ──── n orders (order_id PK, customer_id FK)
orders    (order_id PK)    1 ──── n order_items (order_id FK, product_id FK)
products  (product_id PK)  1 ──── n order_items
```

Quan hệ **một-nhiều** (1-n) là phổ biến nhất: một khách có nhiều đơn, một đơn có nhiều dòng hàng. Khi bạn JOIN từ phía "1" sang phía "n", số dòng sẽ tăng lên. Đó là chuyện bình thường, nhưng phải nhớ khi đếm hoặc cộng.

## 4. Kiểu dữ liệu thường gặp trong PostgreSQL

| Kiểu | Dùng cho | Ví dụ |
|---|---|---|
| `INTEGER`, `BIGINT` | số nguyên | số lượng, mã |
| `NUMERIC(p, s)` | số thập phân chính xác | tiền, tỉ lệ |
| `TEXT`, `VARCHAR(n)` | chuỗi | tên, email |
| `DATE` | ngày | `2026-03-15` |
| `TIMESTAMP` | ngày + giờ | `2026-03-15 08:30:00` |
| `BOOLEAN` | đúng / sai | `true`, `false` |

Hai điều cần nhớ:

- `5 / 2` giữa hai số nguyên cho **2** (cắt phần thập phân). Viết `5 / 2.0` hoặc `5::numeric / 2` để được 2.5.
- **NULL** nghĩa là "không biết" hoặc "không có". NULL không bằng 0 và không bằng chuỗi rỗng. `NULL = NULL` không trả về true, nên phải dùng `IS NULL`.

## 5. Đọc schema trước khi viết query

Mỗi đề bài trên web có mục **Dữ liệu** liệt kê bảng, cột, kiểu và mô tả. Trước khi gõ, hãy tự trả lời:

1. Mỗi dòng của từng bảng là gì (grain)?
2. Các bảng nối với nhau qua cột nào?
3. Cột nào có thể NULL, cột nào chứa chữ chưa làm sạch?
4. Kết quả cần có những cột nào, theo thứ tự nào, làm tròn ra sao?

Năm phút đọc schema tiết kiệm được rất nhiều lần nộp sai.

## 6. Câu SQL đầu tiên

```sql
SELECT full_name, city
FROM customers
WHERE city = 'Ha Noi'
ORDER BY full_name;
```

Đọc từ trên xuống: lấy các cột `full_name`, `city`, từ bảng `customers`, chỉ giữ khách ở Hà Nội, sắp xếp theo tên. Chuỗi đặt trong **nháy đơn** `'...'`; nháy kép `"..."` dành cho tên cột hoặc tên bảng.

## 7. Cách luyện tập trên web

- **Run** chạy query trên dữ liệu mẫu (Test case 1) để bạn xem kết quả ngay.
- **Submit** chấm query trên các test công khai và một **bộ dữ liệu ẩn** khác hẳn dữ liệu mẫu. Vì vậy gõ cứng con số nhìn thấy sẽ không qua.
- Chỉ được dùng câu lệnh `SELECT` / `WITH`; database của bài là PostgreSQL.
- Kết quả được so theo **tên cột**, **giá trị** và **thứ tự dòng** khi đề yêu cầu sắp xếp.

## Checklist

- Biết grain của từng bảng trước khi JOIN hay GROUP BY.
- Phân biệt khóa chính và khóa ngoại để chọn đúng điều kiện JOIN.
- Cẩn thận với NULL và với phép chia số nguyên.
- Đặt tên cột kết quả đúng như đề yêu cầu.
