# Trích lập dự phòng rủi ro

> Chủ đề: **Rủi ro tín dụng và chất lượng khoản vay** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Cuối quý, ngân hàng để dành tiền cho các khoản vay có thể không thu hồi được. Trễ càng lâu, tỷ lệ trích càng cao.

## Dữ liệu

**Sheet `loans`** — 9 khoản vay ở dòng 2-10

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `loan` | văn bản | Khoản vay |
| B | `balance` | số (nguyên) | Dư nợ (triệu VND) |
| C | `dpd` | số (nguyên) | Số ngày quá hạn |
| D | `collateral` | số (nguyên) | Giá trị tài sản bảo đảm được chấp nhận |

**Sheet `rates`** — 5 nhóm ở dòng 2-6, tăng dần

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `min_dpd` | số (nguyên) | Ngày bắt đầu của nhóm |
| B | `group` | văn bản | Nhóm rủi ro |
| C | `rate` | numeric(8,4) | Tỷ lệ trích lập (đã đơn giản hóa cho bài tập) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D10** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `loans` một dòng đáp án; `loan` là tham chiếu tới `loans!A2`, `loans!A3`…

## Yêu cầu

- `risk_group` = dòng cuối của `rates` có `min_dpd` **không vượt quá** `dpd`. Đúng ngày 10 đã là `Watch`.
- `exposure` = `balance` − `collateral`.
- `exposure` không bao giờ dưới **0**. `provision` = `exposure` × tỷ lệ của nhóm, 1 chữ số.

## Kết quả

Bảng đáp án (vùng A1:D10), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `loan` | Khoản vay |
| 2 | `risk_group` | nhóm lấy từ `rates` |
| 3 | `exposure` | phần dư nợ chưa được bảo đảm |
| 4 | `provision` | 1 chữ số |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| loan | risk_group | exposure | provision |
|---|---|---|---|
| L-201 | Watch | 780 | 39 |
| L-202 | Watch | 642 | 32.1 |
| L-203 | Watch | 256 | 12.8 |
| L-204 | Substandard | 2880 | 576 |
| L-205 | Substandard | 1308 | 261.6 |
| L-206 | Current | 1122 | 11.2 |
| L-207 | Loss | 2090 | 2090 |
| L-208 | Watch | 2550 | 127.5 |
| L-209 | Doubtful | 270 | 135 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `VLOOKUP`, `MAX` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
