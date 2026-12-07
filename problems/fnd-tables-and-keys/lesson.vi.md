# Đọc hiểu bảng dữ liệu

Gần như mọi phân tích đều bắt đầu từ một bảng. Bài này dạy bạn đọc bảng cho đúng: một dòng nghĩa là gì, mỗi cột chứa gì, và các bảng nối với nhau thế nào. Đây là phần giới thiệu; khóa SQL và các bài về mô hình dữ liệu cho BI sẽ đi sâu hơn.

## 1. Dòng, cột, kiểu dữ liệu

Bảng `orders`:

| order_id | customer_id | order_date | quantity | amount | status | is_first_order |
|---|---|---|---|---|---|---|
| 1001 | C07 | 2026-03-02 | 2 | 250000 | completed | true |
| 1002 | C12 | 2026-03-02 | 1 | 90000 | cancelled | true |
| 1003 | C07 | 2026-03-05 | 3 | 410000 | completed | false |

- Một **dòng (row / record)** là một lần xuất hiện của một đối tượng: ở đây là một đơn hàng.
- Một **cột (column / field)** là một thuộc tính của đối tượng đó, có một **kiểu dữ liệu** duy nhất:

| Kiểu | Cột ví dụ | Lưu ý |
|---|---|---|
| Integer (số nguyên) | `quantity` | Số nguyên |
| Decimal / numeric | `amount` | Tiền thường lưu dạng số thập phân chính xác, không dùng float |
| Text / string | `status`, `customer_id` | Mã ID thường là text dù trông giống số |
| Date / timestamp | `order_date` | Lưu dạng ngày thật, không lưu dạng chữ như `02/03/2026` |
| Boolean | `is_first_order` | true / false |

Cột sai kiểu gây lỗi âm thầm: ngày lưu dạng text sẽ sắp `10/03` đứng trước `9/03`.

## 2. Primary key và foreign key

- **Primary key (PK, khóa chính)** xác định duy nhất mỗi dòng và không bao giờ rỗng. Trong `orders`, `order_id` là PK: không có hai đơn trùng mã.
- **Foreign key (FK, khóa ngoại)** là cột trỏ đến primary key của một bảng khác. `orders.customer_id` trỏ đến `customers.customer_id`.

![Primary key và foreign key](/lessons/fnd-tables-and-keys/primary-foreign-keys.svg)

```tablejoin
customers | customer_id* | city
C07 | HCMC
C12 | Hanoi
---
orders | order_id* | customer_id> | amount
1001 | C07 | 250000
1002 | C12 | 90000
1003 | C07 | 410000
```

Cùng màu = cùng khách hàng: hai đơn `1001` và `1003` cùng trỏ về khách `C07` ở HCMC, đơn `1002` trỏ về khách `C12` ở Hanoi. Khóa là thứ giúp bạn **join** các bảng trong SQL sau này: muốn tính "doanh thu theo thành phố" thì cần nối hai bảng qua `customer_id`.

## 3. Bảng fact và bảng dimension

Trong warehouse, mỗi bảng thường đóng một trong hai vai trò:

![Star schema với bảng fact và dimension](/lessons/fnd-tables-and-keys/star-schema.svg)

| | **Bảng fact** | **Bảng dimension** |
|---|---|---|
| Chứa | Sự kiện / giao dịch có số liệu để cộng dồn | Thông tin mô tả dùng để lọc và nhóm |
| Ví dụ | `orders`, `payments`, `app_sessions` | `customers`, `products`, `stores`, `dates` |
| Kích thước | Nhiều dòng, tăng mỗi ngày | Ít dòng hơn, thay đổi chậm |
| Cột điển hình | Các khóa + số đo (`amount`, `quantity`) | Khóa + thuộc tính (`city`, `category`, `tier`) |

Quy tắc đơn giản: nếu bạn muốn **cộng hoặc đếm** nó, nó có lẽ nằm trong bảng fact; nếu muốn **nhóm hoặc lọc theo** nó, nó có lẽ nằm trong bảng dimension.

## 4. Grain

**Grain** của một bảng là ý nghĩa của một dòng. Luôn xác định grain trước khi tính toán:

- `orders`: mỗi dòng là một đơn hàng.
- `order_items`: mỗi dòng là một sản phẩm trong một đơn.
- `daily_store_sales`: mỗi dòng là một cửa hàng trong một ngày.

Trộn lẫn grain là lỗi kinh điển. Nếu join `orders` (một dòng mỗi đơn) với `order_items` (nhiều dòng mỗi đơn) rồi cộng `orders.amount`, số tiền của mỗi đơn bị cộng lặp theo số sản phẩm và doanh thu bị thổi phồng.

## Ghi nhớ

- Dòng = một lần xuất hiện; cột = một thuộc tính với một kiểu dữ liệu.
- Primary key xác định một dòng; foreign key trỏ đến primary key của bảng khác.
- Bảng fact chứa sự kiện đo được; bảng dimension mô tả chúng.
- Biết grain trước khi cộng bất cứ thứ gì.
