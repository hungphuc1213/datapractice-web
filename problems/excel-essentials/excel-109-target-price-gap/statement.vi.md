# Giá mục tiêu và chênh lệch giá

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **khó** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Chủ cửa hàng muốn mọi sản phẩm đạt **biên lợi nhuận mục tiêu** ở `settings!C2` và hỏi giá nào đang quá thấp.

## Dữ liệu

**Sheet `products`** — 10 sản phẩm ở dòng 2-11 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product_id` | số (nguyên) | Mã sản phẩm |
| B | `product_name` | văn bản | Tên sản phẩm |
| C | `category` | văn bản | Nhóm hàng |
| D | `unit_cost` | số (2 chữ số thập phân) | Giá vốn một đơn vị (USD) |
| E | `unit_price` | số (2 chữ số thập phân) | Giá bán một đơn vị (USD, chưa VAT) |
| F | `stock_qty` | số (nguyên) | Số đơn vị trong kho (0 = hết hàng) |

**Sheet `settings`** — một dòng (dòng 2): các tham số hiện tại của cửa hàng

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `vat_rate` | số | Thuế suất VAT (0.08 = 8%) |
| B | `fx_rate` | số (nguyên) | Số VND cho 1 USD |
| C | `target_margin` | số | Biên lợi nhuận gộp mục tiêu trên giá bán (0.4 = 40%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:C11** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).

## Yêu cầu

- `target_price` = `unit_cost` ÷ (1 − `target_margin`), làm tròn 2 chữ số thập phân (biên lợi nhuận tính trên **giá bán**, không phải markup trên giá vốn).
- Lấy biên lợi nhuận từ `settings!C2` bằng tham chiếu **tuyệt đối** (`settings!$C$2`).
- `price_gap` = `unit_price` − `target_price` (dùng ô `target_price` đã làm tròn), 2 chữ số thập phân: **âm** nghĩa là giá thấp hơn mục tiêu.

## Kết quả

Bảng đáp án (vùng A1:C11), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | `product_id` ở cùng dòng của `products` |
| 2 | `target_price` | Giá cho đúng biên lợi nhuận mục tiêu: `unit_cost` ÷ (1 − `target_margin`), 2 chữ số thập phân |
| 3 | `price_gap` | `unit_price` − `target_price`, 2 chữ số thập phân (âm = giá đang thấp hơn mục tiêu) |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| product_id | target_price | price_gap |
|---|---|---|
| 550 | 201.15 | 25.64 |
| 552 | 40.69 | -1.67 |
| 554 | 138.82 | -41.58 |
| 555 | 46.89 | 1.35 |
| 556 | 155.31 | 25.99 |
| 560 | 272.44 | -16.26 |
| 561 | 82.47 | 14.9 |
| 564 | 167.6 | 19.84 |
| 565 | 45.22 | -12.21 |
| 566 | 161.53 | -17.32 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
