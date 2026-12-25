# Cần mua bao nhiêu nguyên liệu?

> Chủ đề: **Chi phí, BOM và yield** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Một đại lý vừa đặt xe. Phòng mua hàng muốn biết còn thiếu gì, tính theo gói nguyên.

## Dữ liệu

**Sheet `parts`** — 6 linh kiện ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `part` | văn bản | Linh kiện |
| B | `per_bike` | số (nguyên) | Số lượng mỗi xe |
| C | `yield_rate` | số | Tỷ lệ linh kiện dùng được sau lắp ráp |
| D | `stock` | số (nguyên) | Số lượng trong kho |
| E | `pack_size` | số (nguyên) | Số lượng mỗi gói |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `bikes` | số (nguyên) | Số xe được đặt |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `parts` một dòng đáp án; `part` là tham chiếu tới `parts!A2`, `parts!A3`…

## Yêu cầu

- `gross_need` = `bikes` × `per_bike` ÷ `yield_rate`, làm tròn **lên**.
- `to_buy` = `gross_need` − `stock`, không bao giờ dưới 0.
- `packs` = `to_buy` ÷ `pack_size`, làm tròn **lên**.

## Kết quả

Bảng đáp án (vùng A1:D7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `part` | Linh kiện |
| 2 | `gross_need` | số lượng cần, gồm cả hao hụt |
| 3 | `to_buy` | số lượng còn thiếu trong kho |
| 4 | `packs` | số gói nguyên cần đặt |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| part | gross_need | to_buy | packs |
|---|---|---|---|
| Frame | 945 | 933 | 94 |
| Wheel | 1850 | 1774 | 89 |
| Spoke | 58580 | 55700 | 112 |
| Bolt | 12685 | 11887 | 60 |
| Brake pad | 3738 | 3726 | 75 |
| Saddle | 907 | 0 | 0 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `ROUNDUP`, `MAX` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
