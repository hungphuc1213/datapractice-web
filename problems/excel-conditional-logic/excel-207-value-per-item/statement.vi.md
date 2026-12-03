# Giá trị mỗi món không bị lỗi

> Chủ đề: **Logic điều kiện** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **FreshCart**, một start-up giao hàng tạp hóa (hư cấu). Bộ phận vận hành xuất các đơn trong ngày ra workbook và nhờ bạn biến các quy tắc kinh doanh thành công thức. Marketing muốn biết giá trị trung bình của một món trong mỗi giỏ hàng. Đơn thẻ quà tặng có 0 món.

## Dữ liệu

**Sheet `orders`** — 12 đơn hàng ở dòng 2-13 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `order_id` | số (nguyên) | Mã đơn hàng |
| B | `customer_tier` | văn bản | Hạng khách hàng: Gold, Silver hoặc Basic |
| C | `order_value` | số (2 chữ số thập phân) | Giá trị giỏ hàng (USD) |
| D | `items` | số (nguyên) | Số món hàng (0 = chỉ mua thẻ quà tặng) |
| E | `delivery_km` | số (2 chữ số thập phân) | Khoảng cách từ kho (km) |
| F | `rating` | số (nguyên) | Đánh giá của khách 1-5 (trống = chưa đánh giá) |
| G | `status` | văn bản | Delivered, Late hoặc Cancelled |
| H | `promised_min` | số (nguyên) | Thời gian giao đã hứa (phút) |
| I | `actual_min` | số (nguyên) | Thời gian giao thực tế (phút) |

**Sheet `settings`** — một dòng (dòng 2): các quy tắc kinh doanh hiện tại

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `free_ship_min` | số (2 chữ số thập phân) | Giá trị giỏ hàng từ đó được miễn phí giao (USD) |
| B | `big_order_min` | số (2 chữ số thập phân) | Giá trị giỏ hàng của một đơn lớn (USD) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B13** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi đơn hàng một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`… (không gõ tay mã).

## Yêu cầu

- `value_per_item` = `order_value` ÷ `items`.
- Khi `items` bằng 0 phép chia bị lỗi: hiển thị **0** thay vì lỗi bằng `IFERROR(..., 0)`.
- Làm tròn **2 chữ số thập phân** (`ROUND` nằm trong `IFERROR`).

## Kết quả

Bảng đáp án (vùng A1:B13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `value_per_item` | order_value ÷ items, 2 chữ số thập phân; 0 khi items = 0 |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| order_id | value_per_item |
|---|---|
| 8019 | 1.15 |
| 8020 | 34.74 |
| 8021 | 9.19 |
| 8022 | 23.83 |
| 8023 | 19.92 |
| 8024 | 5.35 |
| 8025 | 1.78 |
| 8026 | 25.63 |
| 8027 | 9.71 |
| 8028 | 3.01 |
| 8029 | 2.94 |
| 8030 | 16.31 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IFERROR`, `ROUND` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
