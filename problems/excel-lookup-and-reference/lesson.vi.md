# Tra cứu & tham chiếu

Bảng giao dịch chỉ lưu **mã** (customer_id, product_code); tên, giá và biểu phí nằm ở các bảng tham chiếu. Phép tra cứu lấy giá trị đi kèm một mã. Bốn công cụ dưới đây xử lý gần như mọi trường hợp.

## 1. VLOOKUP

```text
=VLOOKUP(khóa, bảng, số_thứ_tự_cột, FALSE)
=VLOOKUP(orders!B2, customers!$A$2:$D$13, 2, FALSE)
```

- Khóa được tìm ở **cột đầu tiên** của bảng; kết quả lấy từ cột thứ *n* trên cùng dòng.
- **FALSE = khớp chính xác.** Thiếu nó (hoặc dùng TRUE), VLOOKUP coi cột đầu đã sắp xếp và có thể trả về dòng bên cạnh.
- Bảng tra phải tuyệt đối (`$A$2:$D$13`), nếu không nó sẽ trượt khi kéo xuống.
- Không trả về được cột bên trái khóa, và `số_thứ_tự_cột` sẽ sai nếu ai đó chèn thêm cột.

## 2. XLOOKUP

![XLOOKUP tìm giá trị như thế nào](/lessons/excel-lookup-and-reference/xlookup.svg)

```text
=XLOOKUP(khóa, vùng_tìm, vùng_trả, [nếu_không_thấy], [match_mode], [search_mode])
=XLOOKUP(orders!C2, products!$A$2:$A$11, products!$B$2:$B$11, "Discontinued")
```

| Đối số | Giá trị |
|---|---|
| `if_not_found` | hiển thị gì thay cho `#N/A` |
| `match_mode` | `0` chính xác (mặc định), `-1` chính xác hoặc nhỏ hơn kế tiếp, `1` chính xác hoặc lớn hơn kế tiếp, `2` ký tự đại diện |
| `search_mode` | `1` từ trên xuống (mặc định), `-1` từ dưới lên (kết quả khớp **cuối cùng**) |

Mặc định khớp chính xác, trả về được cột bất kỳ (trái hay phải), và vẫn chạy đúng khi các cột bị dời.

## 3. INDEX + MATCH

```text
=MATCH(khóa, vùng, 0)             vị trí của khóa (1, 2, 3…)
=INDEX(vùng, vị_trí)              giá trị tại một vị trí
=INDEX(customers!$A$2:$A$13, MATCH(tickets!B2, customers!$B$2:$B$13, 0))
```

Hai vùng phải **bắt đầu ở cùng một dòng**: `MATCH(…, B1:B13, 0)` đi với `INDEX(A2:A13, …)` sẽ lệch một dòng.

Tra cứu hai chiều (dòng và cột):

```text
=INDEX(rates!$B$2:$D$5, MATCH(vùng, rates!$A$2:$A$5, 0), MATCH(cân_nặng, rates!$B$1:$D$1, 0))
```

## 4. Khớp gần đúng cho bậc thang

Với các bậc (chiết khấu theo số lượng, bậc thuế, xếp loại) khóa thường nằm **giữa** hai ngưỡng. Sắp các ngưỡng tăng dần, bắt đầu bằng giá trị nhỏ nhất có thể, và dùng khớp gần đúng: nó trả về **ngưỡng lớn nhất <= khóa**.

![Khớp gần đúng cho bảng bậc thang](/lessons/excel-lookup-and-reference/approximate-tiers.svg)

```text
=VLOOKUP(orders!D2, qty_discounts!$A$2:$B$5, 2, TRUE)
=XLOOKUP(orders!D2, qty_discounts!$A$2:$A$5, qty_discounts!$B$2:$B$5, , -1)
```

## 5. Khóa không tồn tại: IFNA và IFERROR

```text
=IFNA(XLOOKUP(mã, các_mã, các_giá), 0)
```

`IFNA` chỉ thay lỗi "không tìm thấy". `IFERROR` còn che cả lỗi gõ sai tên sheet hay sai vùng. Với XLOOKUP, nên dùng đối số `if_not_found`.

## 6. Ký tự đại diện và tra cứu lồng nhau

```text
=XLOOKUP("*"&settings!$A$2&"*", tên, mã, "Not found", 2)              tên chứa từ khóa
=XLOOKUP(XLOOKUP(cid, mã_khách, phân_khúc), các_phân_khúc, tỷ_lệ)      hai bước
```

## 7. Dùng hàm nào?

| Tình huống | Dùng |
|---|---|
| Khóa chính xác, trả về một cột | XLOOKUP (hoặc VLOOKUP …, FALSE) |
| Cột khóa nằm bên phải kết quả | XLOOKUP hoặc INDEX/MATCH |
| Ma trận dòng × cột | INDEX + 2 × MATCH |
| Bậc thang / khoảng | khớp gần đúng trên các ngưỡng đã sắp xếp |
| Bản ghi mới nhất của một khóa | XLOOKUP với search_mode -1 (dữ liệu sắp theo ngày) |
