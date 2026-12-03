# Tìm sản phẩm với ký tự đại diện

> Chủ đề: **Tra cứu & tham chiếu** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu. Đội bán hàng gõ một từ vào `settings!A2` và muốn biết sản phẩm đầu tiên khớp.

## Dữ liệu

**Sheet `products`** — 10 sản phẩm ở dòng 2-11 (sản phẩm ngừng bán không còn trong danh sách)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `product_code` | văn bản | Mã sản phẩm |
| B | `product_name` | văn bản | Tên sản phẩm |
| C | `category` | văn bản | Nhóm hàng |
| D | `unit_price` | số (2 chữ số thập phân) | Giá một đơn vị (USD) |

**Sheet `settings`** — một dòng (dòng 2)

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `keyword` | văn bản | Từ cần tìm trong tên sản phẩm |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:B2** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột.

## Yêu cầu

- Tìm bằng **ký tự đại diện**: XLOOKUP `match_mode` **2**.
- "Chứa" = `*` ở **cả hai** phía: `"*"&settings!$A$2&"*"`.
- Khi không có gì khớp, cả hai ô hiện `"Not found"`.

## Kết quả

Bảng đáp án (vùng A1:B2), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_code` | Mã của sản phẩm đầu tiên có tên chứa từ khóa, hoặc "Not found" |
| 2 | `unit_price` | unit_price của sản phẩm đó, hoặc "Not found" |

**Thứ tự dòng:** Một dòng (dòng 2).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| product_code | unit_price |
|---|---|
| P697A | 214.05 |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Hàm bắt buộc: `XLOOKUP` (đáp án không dùng các hàm này sẽ không được chấp nhận dù số liệu khớp).
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
