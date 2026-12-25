# Đặt bao nhiêu là vừa: EOQ

> Chủ đề: **Hoạch định tồn kho** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Đặt ít thì tốn phí giao nhận, đặt nhiều thì tốn phí lưu kho. Lượng đặt hàng kinh tế nằm ở điểm hai chi phí cân bằng.

## Dữ liệu

**Sheet `items`** — 7 sản phẩm ở dòng 2-8

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `sku` | văn bản | Sản phẩm |
| B | `annual_demand` | số (nguyên) | Nhu cầu mỗi năm |
| C | `order_cost` | số (nguyên) | Chi phí mỗi lần đặt hàng (nghìn VND) |
| D | `unit_cost` | số (nguyên) | Giá vốn một đơn vị (nghìn VND) |
| E | `carton` | số (nguyên) | Số đơn vị mỗi thùng; chỉ bán nguyên thùng |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `holding_rate` | numeric(8,4) | Chi phí lưu kho mỗi năm, tính trên giá vốn (0.2 = 20%) |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:D8** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `items` một dòng đáp án; `sku` là tham chiếu tới `items!A2`, `items!A3`…

## Yêu cầu

- `eoq` = √(2 × `annual_demand` × `order_cost` ÷ (`holding_rate` × `unit_cost`)), 1 chữ số.
- `order_quantity` = `eoq` làm tròn **lên** thành nguyên thùng.
- `annual_cost` = số lần đặt mỗi năm × `order_cost` + **một nửa** `order_quantity` × `holding_rate` × `unit_cost`, 0 chữ số.

## Kết quả

Bảng đáp án (vùng A1:D8), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | Sản phẩm |
| 2 | `eoq` | lượng đặt hàng kinh tế, 1 chữ số |
| 3 | `order_quantity` | nguyên thùng, tính theo đơn vị |
| 4 | `annual_cost` | chi phí đặt hàng + lưu kho, 0 chữ số |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| sku | eoq | order_quantity | annual_cost |
|---|---|---|---|
| SKU-01 | 765.9 | 800 | 9660 |
| SKU-02 | 139.3 | 144 | 4294 |
| SKU-03 | 141.6 | 144 | 4448 |
| SKU-04 | 1039.2 | 1050 | 5612 |
| SKU-05 | 415.1 | 420 | 9382 |
| SKU-06 | 954.6 | 960 | 15274 |
| SKU-07 | 286.1 | 320 | 2476 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `SQRT`, `ROUNDUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
