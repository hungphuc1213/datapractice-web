# Tổng hợp có điều kiện

Phần lớn câu hỏi báo cáo có dạng "tổng / số lượng / trung bình **của các dòng thỏa điều kiện**": doanh thu vùng North, số đơn web shop, doanh số tháng 3. Họ hàm `…IFS` trả lời chúng mà không cần lọc hay cột phụ.

## 1. Họ hàm IFS

| Hàm | Trả về | Dạng |
|---|---|---|
| `SUMIFS` | tổng | `SUMIFS(vùng_tổng, vùng1, đk1, vùng2, đk2, …)` |
| `COUNTIFS` | số dòng | `COUNTIFS(vùng1, đk1, …)` |
| `AVERAGEIFS` | trung bình | `AVERAGEIFS(vùng_tb, vùng1, đk1, …)` |
| `MAXIFS` / `MINIFS` | lớn nhất / nhỏ nhất | `MAXIFS(vùng_max, vùng1, đk1, …)` |

![Cấu tạo của SUMIFS](/lessons/excel-conditional-aggregation/sumifs-anatomy.svg)

- Mọi vùng có **cùng kích thước** (ở đây là dòng 2-31).
- Mọi điều kiện phải cùng TRUE (AND).
- `AVERAGEIFS` và `MAXIFS` bỏ qua ô trống của vùng giá trị; `AVERAGEIFS` trả về `#DIV/0!` khi không có dòng nào khớp.
- Hàm cũ `SUMIF(vùng, đk, vùng_tổng)` đặt vùng tổng ở **cuối**. Nên dùng SUMIFS: một dạng cho mọi trường hợp.

```text
=SUMIFS(sales!$H$2:$H$31, sales!$C$2:$C$31, $A2, sales!$J$2:$J$31, "No")
```

## 2. Điều kiện

| Điều kiện | Ý nghĩa |
|---|---|
| `"North"` hoặc `$A2` | bằng (chữ không phân biệt hoa thường) |
| `">=100"` | so sánh số, viết dưới dạng chữ |
| `">="&settings!$C$2` | so sánh với một ô: nối toán tử và ô bằng `&` |
| `"<>"` | khác trống; `""` = trống |
| `"NOVA-*"` | ký tự đại diện: `*` ký tự bất kỳ, `?` một ký tự |
| `settings!$D$2&"*"` | bắt đầu bằng chữ trong một ô |

Viết `">=settings!C2"` trong ngoặc kép là so với chữ "settings!C2", không phải với ô.

## 3. Bố cục báo cáo: nhãn + một công thức

Đặt các nhóm thành nhãn (cột A: vùng, tháng…) và tham chiếu nhãn trong điều kiện:

![Báo cáo dạng bảng chéo từ một công thức](/lessons/excel-conditional-aggregation/report-layout.svg)

```text
B2: =SUMIFS(sales!$H$2:$H$31, sales!$C$2:$C$31, $A2, sales!$J$2:$J$31, "No")
```

Vùng dữ liệu là **tuyệt đối**; nhãn là `$A2` (cố định cột, dòng di chuyển), nên B2 kéo xuống được cho mọi vùng.

Với **bảng chéo** (vùng theo dòng, dòng sản phẩm theo cột), cố định cột của nhãn bên trái và dòng của nhãn phía trên:

```text
B2: =SUMIFS(sales!$H$2:$H$31, sales!$C$2:$C$31, $A2, sales!$E$2:$E$31, B$1)
```

## 4. Khoảng thời gian

Ngày là số, nên một giai đoạn là hai điều kiện trên cùng cột ngày:

```text
=SUMIFS(dt, ngày, ">="&settings!$A$2, ngày, "<="&settings!$B$2)        tính cả hai đầu
=SUMIFS(dt, ngày, ">="&$A2, ngày, "<="&EOMONTH($A2,0))                 tháng của A2
```

`EOMONTH(ngày, 0)` = ngày cuối tháng; `EOMONTH(ngày, -1)+1` = ngày đầu tháng.

## 5. Điều kiện HOẶC

Các điều kiện trong một SUMIFS được ghép bằng AND, nên `region = North` **và** `region = East` không bao giờ khớp. Với HOẶC, cộng mỗi giá trị một SUMIFS:

```text
=SUMIFS(dt, region, "North", channel, "Online") + SUMIFS(dt, region, "East", channel, "Online")
```

## 6. Tỷ trọng trên tổng

```text
=ROUND(SUMIFS(dt, region, $A2, ret, "No") / SUMIFS(dt, ret, "No"), 4)
```

Tử số và mẫu số phải dùng **cùng bộ lọc** (ở đây: giao dịch không bị trả), nếu không các tỷ trọng cộng lại không bằng 100%.
