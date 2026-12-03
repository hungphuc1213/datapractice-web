# Tổng doanh thu theo tuần

> Chủ đề: **Nền tảng bảng tính & tham chiếu ô** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức. Câu hỏi đầu tiên: quý này cửa hàng thu được bao nhiêu?

## Dữ liệu

**Sheet `weekly_sales`** — 8 tuần ở dòng 2-9 trên mọi test

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `week` | số (nguyên) | Số thứ tự tuần trong quý |
| B | `online` | số (2 chữ số thập phân) | Doanh thu cửa hàng online (USD) |
| C | `in_store` | số (2 chữ số thập phân) | Doanh thu cửa hàng trực tiếp (USD) |
| D | `returns` | số (2 chữ số thập phân) | Tiền hoàn trả cho khách (USD) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `total_online`, `total_in_store`, `total_returns`: **tổng** của từng cột trong `weekly_sales` qua **cả 8 tuần** (dòng 2-9).
- `net_revenue` gồm **cả hai** kênh: `total_online` + `total_in_store` (tham chiếu ô `A2` và `B2`).
- Tiền hoàn trả bị **trừ** đi: `net_revenue` = `total_online` + `total_in_store` − `total_returns`.

## Kết quả

Bảng đáp án (vùng A1:D2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `total_online` | Tổng `online` của 8 tuần |
| 2 | `total_in_store` | Tổng `in_store` |
| 3 | `total_returns` | Tổng `returns` |
| 4 | `net_revenue` | total_online + total_in_store − total_returns |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| total_online | total_in_store | total_returns | net_revenue |
|---|---|---|---|
| 55880.18 | 54270.71 | 2754.88 | 107396.01 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUM` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
