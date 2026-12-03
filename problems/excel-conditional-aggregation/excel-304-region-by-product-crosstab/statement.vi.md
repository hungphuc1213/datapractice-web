# Bảng chéo vùng × dòng sản phẩm

> Chủ đề: **Tổng hợp có điều kiện** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **PeakForm**, một chuỗi bán lẻ đồ thể thao (hư cấu) có cửa hàng và web shop ở bốn vùng. Dữ liệu bán hàng của quý nằm ở sheet `sales`; giao dịch bị trả hàng (`returned` = Yes) không được tính vào doanh thu. Bộ phận mua hàng muốn một bảng: vùng theo dòng, dòng sản phẩm theo cột.

## Dữ liệu

**Sheet `sales`** — 30 giao dịch ở dòng 2-31 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `sale_id` | số (nguyên) | Mã giao dịch |
| B | `sale_date` | ngày | Ngày bán (quý 1/2026) |
| C | `region` | văn bản | North, South, East hoặc West |
| D | `channel` | văn bản | Online hoặc Store |
| E | `product_line` | văn bản | Apparel, Shoes hoặc Gear |
| F | `sku` | văn bản | Mã hàng: tiền tố thương hiệu + số (vd. NOVA-1042) |
| G | `units` | số (nguyên) | Số đơn vị bán |
| H | `revenue` | số (2 chữ số thập phân) | Doanh thu của giao dịch (USD) |
| I | `discount_pct` | số | Mức giảm giá (0.1 = 10%; trống = không giảm) |
| J | `returned` | văn bản | Yes nếu hàng bị trả lại, ngược lại No |

**Sheet `settings`** — một dòng (dòng 2): tham số của báo cáo

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `start_date` | ngày | Ngày đầu của khoảng báo cáo |
| B | `end_date` | ngày | Ngày cuối của khoảng báo cáo (tính cả ngày này) |
| C | `big_sale_min` | số (2 chữ số thập phân) | Doanh thu từ đó một giao dịch được coi là lớn (USD) |
| D | `sku_prefix` | văn bản | Tiền tố thương hiệu cần phân tích (vd. NOVA-) |

## Sheet Answer

Điền công thức vào các ô được tô màu **B2:D5** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Cột A (vùng) và dòng 1 (dòng sản phẩm) đã điền sẵn: viết **một** công thức ở B2 rồi kéo sang phải và xuống tới D5.

## Yêu cầu

- Điều kiện vùng là `$A2`: **cột** được cố định để vẫn trỏ về cột A khi kéo sang phải.
- Điều kiện dòng sản phẩm là `B$1`: **dòng** được cố định để vẫn trỏ về nhãn ở dòng 1 khi kéo xuống.
- Chỉ tính giao dịch không bị trả (`returned` = "No").

## Kết quả

Bảng đáp án (vùng A1:D5), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | Vùng (đã điền sẵn) |
| 2 | `Apparel` | Doanh thu Apparel (không bị trả) |
| 3 | `Shoes` | Doanh thu Shoes (không bị trả) |
| 4 | `Gear` | Doanh thu Gear (không bị trả) |

**Thứ tự dòng:** Mỗi vùng ở cột A một dòng (đã điền sẵn).

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| region | Apparel | Shoes | Gear |
|---|---|---|---|
| North | 592.33 | 55.24 | 538.76 |
| South | 628.45 | 210.34 | 1262.78 |
| East | 334.44 | 2167.45 | 0 |
| West | 196.58 | 394.84 | 425.94 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUMIFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
