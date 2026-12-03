# Phí giao hàng từ bảng ma trận

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Bảng giá của đơn vị giao hàng là một ma trận: vùng theo cột A, nhóm cân nặng theo dòng 1.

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

**Sheet `rates`** — 4 vùng ở dòng 2-5, nhóm cân nặng là tiêu đề cột ở B1:D1

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `zone` | văn bản | Vùng giao hàng |
| B | `w_0_1kg` | số (2 chữ số thập phân) | Phí cho kiện tới 1 kg (USD) |
| C | `w_1_5kg` | số (2 chữ số thập phân) | Phí cho 1-5 kg |
| D | `w_5_20kg` | số (2 chữ số thập phân) | Phí cho 5-20 kg |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B21** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…

## Yêu cầu

- Dòng của ma trận = vị trí **vùng** của đơn trong `rates!$A$2:$A$5`; cột = vị trí **nhóm cân nặng** trong `rates!$B$1:$D$1`.
- Vùng tiêu đề `B1:D1` phủ đúng các cột của ma trận `B2:D5`, để cột 1 của MATCH là cột 1 của INDEX.
- Mọi vùng đều **tuyệt đối**.

## Kết quả

Bảng đáp án (vùng A1:B21), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `shipping_rate` | Phí theo vùng (dòng) và nhóm cân nặng (cột) của đơn |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (20/20 dòng)

| order_id | shipping_rate |
|---|---|
| 74409 | 3.6 |
| 74410 | 20.3 |
| 74411 | 9.81 |
| 74412 | 6.2 |
| 74413 | 9.81 |
| 74414 | 20.3 |
| 74415 | 4.46 |
| 74416 | 6.55 |
| 74417 | 6.2 |
| 74418 | 5.7 |
| 74419 | 11.79 |
| 74420 | 11.79 |
| 74421 | 2 |
| 74422 | 6.2 |
| 74423 | 3.6 |
| 74424 | 4.46 |
| 74425 | 6.2 |
| 74426 | 6.2 |
| 74427 | 9.81 |
| 74428 | 3.16 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `INDEX`, `MATCH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
