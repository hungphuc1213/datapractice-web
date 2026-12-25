# Viết SQL cùng AI

Trợ lý AI viết một query bốn mươi dòng trong năm giây. Query chạy không lỗi, biểu đồ trông rất ổn. Hai tuần sau, Finance báo doanh thu cao hơn thực tế 18%, và nguyên nhân là một phép join sai.

AI giúp bạn viết nhanh hơn rất nhiều, nên phần việc còn lại của bạn là đọc cho kỹ. Bài này chỉ cho bạn nên nhìn vào đâu trước khi đọc một query lạ, ba lỗi AI hay mắc nhất, và bốn phép kiểm tra làm xong trong khoảng năm phút.

## Chuẩn bị một thẻ ngữ cảnh

Mô hình biết SQL nhưng không biết các bảng của bạn. Thay vì giải thích lại mỗi lần, bạn viết sẵn một đoạn mô tả ngắn rồi dán vào đầu mỗi cuộc trò chuyện.

```prompt-good
Database: PostgreSQL 16
Các bảng:
orders(order_id PK, customer_id, order_ts timestamp, status, amount): một dòng = một đơn hàng
payments(payment_id PK, order_id FK, paid_amount, paid_at): một đơn có thể có 0, 1 hoặc nhiều lần thanh toán
Quy tắc: doanh thu = SUM(orders.amount) với status = 'completed'
Số tiền tính bằng VND. order_ts là giờ Việt Nam (Asia/Ho_Chi_Minh).
Lưu ý: tài khoản thử nghiệm có customer_id < 100, phải loại ra.
```

Câu "một đơn có thể có 0, 1 hoặc nhiều lần thanh toán" trông rất bình thường, nhưng nó ngăn được hai lỗi cùng lúc: đếm một đơn hai lần, và làm mất những đơn chưa thanh toán.

Để viết thẻ này cho nhanh, bạn chép tên cột và kiểu dữ liệu từ định nghĩa bảng, rồi tự thêm những điều database không ghi, như grain, quy tắc nghiệp vụ và các chỗ dễ nhầm.

## Đọc query theo thứ tự rủi ro

Thói quen của nhiều người là đọc từ `SELECT` trở xuống. Thật ra phần này ít lỗi nhất. Bạn nên bắt đầu từ `FROM` và `JOIN`, nơi số dòng có thể tăng lên hoặc mất đi.

![Đọc query theo thứ tự rủi ro](/lessons/ai-assisted-sql/read-order.vi.svg)

| Thứ tự | Phần | Câu hỏi |
|---|---|---|
| 1 | `FROM` và `JOIN` | Sau mỗi phép join, một dòng đại diện cho cái gì? |
| 2 | `WHERE` | Dòng nào biến mất? Ngày tháng và NULL đã xử lý chưa? |
| 3 | `GROUP BY` | Đúng mức chi tiết của câu hỏi chưa? |
| 4 | Phép tính | Chia số nguyên? Trung bình của trung bình? |
| 5 | `SELECT` | Tên cột, làm tròn, thứ tự |

## Lỗi thứ nhất: dòng bị nhân lên

Khi bảng thứ hai có nhiều dòng khớp với một dòng của bảng thứ nhất, phép join sẽ lặp lại dòng đó. Hiện tượng này gọi là **fan-out**, và mọi phép cộng phía sau đều bị đội lên.

![Fan-out trong phép join](/lessons/ai-assisted-sql/fan-out.vi.svg)

Lấy đơn số 7 làm ví dụ. Đơn này trị giá 500 và được trả làm hai lần, 300 rồi 200. Sau khi join `orders` với `payments`, đơn 7 nằm trên hai dòng và dòng nào cũng mang giá trị 500. Kết quả là `SUM(amount)` trả về 1.000.

```sql
-- Sai: giá trị đơn bị lặp theo từng lần thanh toán
SELECT SUM(o.amount) AS revenue, SUM(p.paid_amount) AS paid
FROM orders o JOIN payments p ON p.order_id = o.order_id;

-- Đúng: gộp về một dòng mỗi đơn trước khi join
WITH pay AS (
    SELECT order_id, SUM(paid_amount) AS paid
    FROM payments GROUP BY order_id
)
SELECT SUM(o.amount) AS revenue, SUM(COALESCE(pay.paid, 0)) AS paid
FROM orders o LEFT JOIN pay ON pay.order_id = o.order_id;
```

Nhiều người thử sửa bằng `SUM(DISTINCT amount)`. Cách này có vẻ đúng với đơn số 7, nhưng nó cũng gộp luôn hai đơn khác nhau tình cờ cùng có giá 500. Bạn nên đưa bảng thanh toán về mỗi đơn một dòng trước khi join.

## Lỗi thứ hai: dòng biến mất

Lỗi này khó thấy hơn vì không có cảnh báo nào. Query do AI viết thường làm mất dòng theo ba cách:

| Dấu hiệu | Cái gì biến mất | Cách sửa |
|---|---|---|
| `JOIN` ở chỗ cần `LEFT JOIN` | Cửa hàng không bán được gì | Bắt đầu từ danh sách đầy đủ, dùng `LEFT JOIN` |
| `LEFT JOIN` nhưng lọc ở `WHERE` | Lại chính các dòng đó | Chuyển điều kiện vào `ON` |
| `status <> 'cancelled'` | Dòng có status là NULL | `status IS DISTINCT FROM 'cancelled'` |

Query dưới đây giữ được mọi cửa hàng, kể cả khi tháng 6 cửa hàng đó không bán được đơn nào:

```sql
-- Cửa hàng nào cũng còn, kể cả khi tháng 6 không có đơn
SELECT s.store_name, COUNT(o.order_id) AS orders
FROM stores s
LEFT JOIN orders o
       ON o.store_id = s.store_id
      AND o.order_ts >= DATE '2026-06-01'
      AND o.order_ts <  DATE '2026-07-01'
GROUP BY s.store_name;
```

Bạn để ý chỗ `COUNT(o.order_id)`. Nếu đổi thành `COUNT(*)`, cửa hàng không có đơn vẫn bị tính là 1.

## Lỗi thứ ba: thiếu ngày cuối tháng

Điều kiện `BETWEEN '2026-06-01' AND '2026-06-30'` nhìn rất hợp lý. Nhưng nếu cột là timestamp, nó dừng lại lúc 0 giờ sáng ngày 30/6, nên gần như cả ngày cuối tháng bị bỏ ra ngoài, tương đương khoảng 3% doanh số tháng.

```sql
WHERE order_ts >= DATE '2026-06-01'
  AND order_ts <  DATE '2026-07-01'   -- ngày đầu tiên KHÔNG lấy
```

Cách viết này đúng với cả date lẫn timestamp, và bạn không cần nhớ tháng đó có bao nhiêu ngày.

## Bốn phép kiểm tra trong năm phút

| Phép kiểm tra | Cách làm | Bắt được gì |
|---|---|---|
| Tổng | So tổng với riêng bảng nguồn | Fan-out, mất dòng |
| Grain | `COUNT(*)` so với `COUNT(DISTINCT key)` | Dòng trùng |
| Một ca cụ thể | Tự tính tay một đơn hàng | Logic sai |
| Các biên | Ngày đầu, ngày cuối, NULL, số 0 | Lỗi biên |

Phép kiểm tra tổng thường cho nhiều thông tin nhất. Giả sử báo cáo ghi 11,8 tỷ, còn khi cộng thẳng từ bảng `orders` với đơn hoàn tất bạn được 10,0 tỷ. Báo cáo cao hơn 18%, nên khả năng lớn là có dòng bị nhân lên. Nếu con số thấp hơn, bạn đi tìm chỗ làm mất dòng. Chưa cần đọc query, bạn đã biết nên tìm loại lỗi nào.

Bạn có thể nhờ AI soạn các query kiểm tra, miễn là chính bạn chạy và đọc kết quả:

```prompt
Đây là query bạn đã viết và định nghĩa các bảng. Hãy viết 3 query kiểm tra ngắn:
1) tổng tính từ riêng bảng nguồn, 2) danh sách khóa xuất hiện nhiều hơn một lần, 3) các dòng của ngày đầu và ngày cuối.
Nói rõ kết quả nào sẽ chứng minh query chính bị sai.
```

> [!TRY]
>
> ```sql
> SELECT c.city, SUM(o.amount) AS revenue, COUNT(o.order_id) AS orders
> FROM customers c
> LEFT JOIN orders o ON o.customer_id = c.customer_id
> LEFT JOIN reviews r ON r.order_id = o.order_id
> WHERE o.status = 'completed'
> GROUP BY c.city;
> ```
>
> Một đơn có thể có nhiều review, và team muốn thấy tất cả thành phố. Query này đang có hai lỗi, bạn tìm thử nhé.

> [!ANSWER]
>
> Lỗi đầu tiên là fan-out: bảng `reviews` làm mỗi đơn lặp lại theo số review. Bảng này cũng chẳng được dùng đến, nên bỏ đi là xong.
>
> Lỗi thứ hai là mất dòng: `WHERE o.status = ...` loại luôn những thành phố không có đơn hoàn tất. Bạn chuyển điều kiện này vào `ON` của phép join đầu tiên, rồi dùng `COALESCE(SUM(o.amount), 0)` để các thành phố đó hiện số 0.

## Tóm lại

Query chạy được chưa chắc đã đúng. Hãy đọc phần join trước, phần tên cột để sau cùng. Khi tổng cao bất thường, tìm chỗ dòng bị nhân lên; khi tổng thấp, tìm chỗ dòng bị rơi mất. Với khoảng thời gian, dùng `>=` ngày đầu kỳ này và `<` ngày đầu kỳ sau.
