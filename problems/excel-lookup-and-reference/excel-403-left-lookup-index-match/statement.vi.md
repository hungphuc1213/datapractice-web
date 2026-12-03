# Tra cứu sang trái với INDEX / MATCH

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Nhân viên hỗ trợ gõ tên khách hàng; hệ thống CRM cần mã khách hàng, nằm **bên trái** cột tên.

## Dữ liệu

**Sheet `tickets`** — 10 yêu cầu ở dòng 2-11

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `ticket_id` | số (nguyên) | Mã yêu cầu hỗ trợ |
| B | `customer_name` | văn bản | Tên do nhân viên hỗ trợ nhập (khớp với `customers`) |
| C | `issue` | văn bản | Loại vấn đề |

**Sheet `customers`** — 12 khách hàng ở dòng 2-13

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `customer_id` | số (nguyên) | Mã khách hàng (danh sách **không** được sắp xếp) |
| B | `customer_name` | văn bản | Họ tên |
| C | `city` | văn bản | Thành phố |
| D | `segment` | văn bản | Consumer, Business hoặc Education |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B11** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi yêu cầu một dòng đáp án, theo thứ tự của sheet `tickets`; `ticket_id` là tham chiếu tới `tickets!A2`, `tickets!A3`…

## Yêu cầu

- MATCH tìm dòng của tên (khớp chính xác, `0`); **INDEX trả về cột mã** `customers!A`, nằm bên trái cột tên.
- Vùng của MATCH và vùng của INDEX bắt đầu ở **cùng một dòng** (cả hai `2:13`), để vị trí n trỏ đúng cùng một khách.
- Cả hai vùng đều **tuyệt đối**.

## Kết quả

Bảng đáp án (vùng A1:B11), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ticket_id` | `ticket_id` ở cùng dòng của `tickets` |
| 2 | `customer_id` | Mã của khách hàng có tên trên yêu cầu |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| ticket_id | customer_id |
|---|---|
| 900 | 152 |
| 901 | 288 |
| 902 | 272 |
| 903 | 152 |
| 904 | 374 |
| 905 | 286 |
| 906 | 286 |
| 907 | 374 |
| 908 | 374 |
| 909 | 392 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `INDEX`, `MATCH` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
