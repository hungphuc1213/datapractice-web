# Kiểm tra cam kết thời gian giao

> Chủ đề: **Logic điều kiện** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **FreshCart**, một start-up giao hàng tạp hóa (hư cấu). Bộ phận vận hành xuất các đơn trong ngày ra workbook và nhờ bạn biến các quy tắc kinh doanh thành công thức. Hợp đồng với đơn vị giao hàng định nghĩa ba mức: đúng hạn, hơi trễ (trễ tối đa 10 phút), trễ.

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

- `"On time"` khi `actual_min` **<=** `promised_min` (giao đúng phút đã hứa là đúng hạn).
- Ngược lại `"Slightly late"` khi độ trễ **tối đa 10** phút (`<= 10`), còn lại `"Late"`.
- Độ trễ là `actual_min` − `promised_min` (dương khi trễ).

## Kết quả

Bảng đáp án (vùng A1:B13), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `order_id` | `order_id` ở cùng dòng của `orders` |
| 2 | `sla` | "On time", "Slightly late" hoặc "Late" |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| order_id | sla |
|---|---|
| 5818 | Slightly late |
| 5819 | Late |
| 5820 | On time |
| 5821 | Late |
| 5822 | Late |
| 5823 | Late |
| 5824 | Slightly late |
| 5825 | On time |
| 5826 | Late |
| 5827 | Slightly late |
| 5828 | Late |
| 5829 | Late |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
