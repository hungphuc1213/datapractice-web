# Nhóm RFM của từng khách

> Chủ đề: **Giữ chân khách hàng và CRM** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Thứ Hai team CRM sẽ gửi bốn loại tin nhắn khác nhau. Hãy phân nhóm tám khách mẫu trước khi áp dụng quy tắc.

## Dữ liệu

**Sheet `customers`** — 8 khách hàng ở dòng 2-9

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `customer_id` | văn bản | Khách hàng |
| B | `last_order` | ngày | Ngày đặt đơn cuối |
| C | `orders` | số (nguyên) | Số đơn trong kỳ |
| D | `spent` | số (nguyên) | Số tiền đã chi (nghìn VND) |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `report_date` | ngày | Ngày báo cáo |
| B | `active_days` | số (nguyên) | Còn hoạt động nếu không quá số ngày này |
| C | `loyal_orders` | số (nguyên) | Thân thiết từ số đơn này |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D9** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `customers` một dòng đáp án; `customer_id` là tham chiếu tới `customers!A2`, `customers!A3`…

## Yêu cầu

- Khách còn hoạt động khi `recency_days` **không quá** `active_days`.
- Khách thân thiết **từ** `loyal_orders` đơn trở lên. Hoạt động và thân thiết → `Champion`, chỉ hoạt động → `Active`.
- Im lặng nhưng thân thiết → `At risk`. Im lặng và không thân thiết → `Lost`.

## Kết quả

Bảng đáp án (vùng A1:D9), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | Khách hàng |
| 2 | `recency_days` | số ngày từ đơn cuối đến ngày báo cáo |
| 3 | `avg_order` | số tiền ÷ số đơn, 1 chữ số |
| 4 | `segment` | Champion, Active, At risk hoặc Lost |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| customer_id | recency_days | avg_order | segment |
|---|---|---|---|
| C101 | 5 | 257 | Champion |
| C102 | 20 | 873.6 | Champion |
| C103 | 60 | 546 | Champion |
| C104 | 90 | 285 | Active |
| C105 | 130 | 799.9 | At risk |
| C106 | 30 | 338 | Active |
| C107 | 200 | 216 | At risk |
| C108 | 91 | 162 | At risk |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `IF` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
