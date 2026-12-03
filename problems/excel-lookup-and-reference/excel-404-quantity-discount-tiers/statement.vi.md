# Bậc chiết khấu theo số lượng (khớp gần đúng)

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Đơn số lượng lớn được giảm theo bậc: một bậc áp dụng **từ** `min_qty` của nó cho tới bậc kế tiếp.

## Dữ liệu

**Sheet `orders`** — 20 đơn ở dòng 2-21, sắp theo ngày

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `order_id` | số (nguyên) | Mã đơn |
| B | `customer_id` | số (nguyên) | Mã khách hàng (xem `customers`) |
| C | `product_code` | văn bản | Mã sản phẩm (xem `products`) |
| D | `qty` | số (nguyên) | Số lượng đặt |
| E | `zone` | văn bản | Vùng giao hàng (Zone 1-4) |
| F | `weight_band` | văn bản | Nhóm cân nặng kiện hàng: w_0_1kg, w_1_5kg hoặc w_5_20kg |
| G | `order_date` | ngày | Ngày đặt (đơn được sắp theo ngày) |

**Sheet `qty_discounts`** — 4 bậc ở dòng 2-5

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `min_qty` | số (nguyên) | Số lượng nhỏ nhất của bậc (sắp tăng dần, dòng đầu là 1) |
| B | `discount_pct` | số | Mức giảm của bậc (0.05 = 5%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…

## Yêu cầu

- Dùng khớp **gần đúng** (`VLOOKUP(…, TRUE)`): phần lớn số lượng nằm giữa hai ngưỡng.
- Bậc là **ngưỡng lớn nhất <= số lượng** (số lượng đúng bằng ngưỡng thì thuộc bậc đó).
- Bảng bậc `qty_discounts!$A$2:$B$5` là **tuyệt đối**.

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `discount_pct` | Mức giảm của bậc chứa số lượng đó |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | discount_pct |
|---|---|
| 77196 | 0 |
| 77197 | 0.1 |
| 77198 | 0.1 |
| 77199 | 0 |
| 77200 | 0 |
| 77201 | 0 |
| 77202 | 0 |
| 77203 | 0 |
| 77204 | 0.05 |
| 77205 | 0 |
| 77206 | 0.12 |
| 77207 | 0.05 |
| 77208 | 0 |
| 77209 | 0 |
| 77210 | 0 |
| 77211 | 0 |
| 77212 | 0 |
| 77213 | 0 |
| 77214 | 0 |
| 77215 | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `VLOOKUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
