# Doanh thu theo vùng

> Chủ đề: **Tổng hợp có điều kiện** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **PeakForm**, một chuỗi bán lẻ đồ thể thao (hư cấu) có cửa hàng và web shop ở bốn vùng. Dữ liệu bán hàng của quý nằm ở sheet `sales`; giao dịch bị trả hàng (`returned` = Yes) không được tính vào doanh thu. Các quản lý vùng muốn biết doanh thu quý của vùng mình.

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

Điền công thức vào các ô được tô màu **B2:B5** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `revenue` = tổng cột `revenue` (H) của vùng ở cột A: `SUMIFS(vùng_tổng, vùng_điều_kiện, điều_kiện)`, vùng tổng đứng đầu.
- Dùng vùng **tuyệt đối** (`sales!$H$2:$H$31`…) và `$A2` để công thức ở B2 kéo xuống B5 mà không bị lệch.
- Chỉ tính giao dịch có `returned` = **"No"**: thêm một cặp điều kiện thứ hai.

## Kết quả

Bảng đáp án (vùng A1:B5), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | Vùng (đã điền sẵn) |
| 2 | `revenue` | Doanh thu các giao dịch không bị trả của vùng (returned = No) |

**Thứ tự dòng:** Mỗi nhãn ở cột A một dòng (đã điền sẵn).

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| region | revenue |
|---|---|
| North | 437.53 |
| South | 0 |
| East | 3116.94 |
| West | 3194.37 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUMIFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
