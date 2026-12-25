# Net interest margin (NIM)

> Chủ đề: **Ngân hàng kiếm tiền thế nào** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). NIM là con số nhà đầu tư đọc đầu tiên trong báo cáo ngân hàng: ngân hàng giữ lại bao nhiêu lãi trên mỗi đồng tài sản sinh lãi.

## Dữ liệu

**Sheet `book`** — 7 khoản mục ở dòng 2-8

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `item` | văn bản | Khoản mục |
| B | `kind` | văn bản | earning_asset, other_asset hoặc liability |
| C | `avg_balance` | số (nguyên) | Số dư bình quân (tỷ VND) |
| D | `interest` | số (2 chữ số thập phân) | Lãi thu (tài sản) hoặc lãi trả (nguồn vốn) trong kỳ |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `months` | số (nguyên) | Độ dài kỳ báo cáo tính theo tháng |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- `net_interest_income` = lãi của các dòng `earning_asset` − lãi của các dòng `liability`.
- Mọi tỷ lệ đều **quy năm**: × 12 ÷ `months`. `asset_yield` và `cost_of_funds` dùng lãi và số dư của riêng nhóm đó.
- `nim` = net interest income quy năm ÷ số dư bình quân của riêng **tài sản sinh lãi**.

## Kết quả

Bảng đáp án (vùng A1:D2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `net_interest_income` | lãi thu − lãi trả, 1 chữ số |
| 2 | `nim` | NIM quy năm, 4 chữ số |
| 3 | `asset_yield` | lợi suất quy năm của tài sản sinh lãi, 4 chữ số |
| 4 | `cost_of_funds` | chi phí vốn quy năm, 4 chữ số |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| net_interest_income | nim | asset_yield | cost_of_funds |
|---|---|---|---|
| 221.5 | 0.0557 | 0.0917 | 0.0373 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SUMIFS` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
