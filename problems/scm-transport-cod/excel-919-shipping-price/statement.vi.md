# Khối lượng quy đổi và giá cước

> Chủ đề: **Chi phí vận chuyển và COD** · Độ khó: **dễ** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Xe thường đầy chỗ trước khi đủ nặng. Vì vậy đơn vị vận chuyển tính tiền cả thể tích lẫn khối lượng.

## Dữ liệu

**Sheet `parcels`** — 9 kiện ở dòng 2-10

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `parcel` | văn bản | Kiện hàng |
| B | `weight_kg` | số (2 chữ số thập phân) | Khối lượng cân được (kg) |
| C | `length_cm` | số (nguyên) | Dài (cm) |
| D | `width_cm` | số (nguyên) | Rộng (cm) |
| E | `height_cm` | số (nguyên) | Cao (cm) |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `divisor` | số (nguyên) | Hệ số quy đổi (cm³ mỗi kg) |
| B | `base_kg` | số (nguyên) | Số kg gồm trong giá cơ bản |
| C | `base_price` | số (nguyên) | Giá cơ bản (VND) |
| D | `extra_per_kg` | số (nguyên) | Giá mỗi kg tiếp theo (VND) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D10** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `parcels` một dòng đáp án; `parcel` là tham chiếu tới `parcels!A2`, `parcels!A3`…

## Yêu cầu

- `volumetric_kg` = dài × rộng × cao ÷ `divisor`, 2 chữ số. Khối lượng tính cước là số **lớn hơn** giữa cân nặng thật và khối lượng quy đổi.
- `chargeable_kg` làm tròn **lên** thành kg nguyên.
- `price` = `base_price` + `extra_per_kg` cho mỗi kg **vượt quá** `base_kg`.

## Kết quả

Bảng đáp án (vùng A1:D10), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `parcel` | Kiện hàng |
| 2 | `volumetric_kg` | 2 chữ số |
| 3 | `chargeable_kg` | số kg nguyên |
| 4 | `price` | VND |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| parcel | volumetric_kg | chargeable_kg | price |
|---|---|---|---|
| P-01 | 0.96 | 5 | 35500 |
| P-02 | 18 | 18 | 94000 |
| P-03 | 2.39 | 9 | 53500 |
| P-04 | 3.42 | 4 | 31000 |
| P-05 | 0.5 | 5 | 35500 |
| P-06 | 4.7 | 8 | 49000 |
| P-07 | 0.4 | 1 | 22000 |
| P-08 | 3.17 | 8 | 49000 |
| P-09 | 2.57 | 4 | 31000 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `MAX`, `ROUNDUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
