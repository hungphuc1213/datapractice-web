# Nền tảng bảng tính & tham chiếu ô

Bảng tính là một lưới các **ô**. Cột đánh chữ (A, B, C…), dòng đánh số (1, 2, 3…), nên `B3` là cột B, dòng 3. Một **workbook** chứa nhiều **sheet**. Trong khóa học này, mỗi bảng dữ liệu là một sheet mang tên bảng, header ở dòng 1 và dữ liệu từ dòng 2. Bạn trả lời trên sheet `Answer` bằng cách gõ công thức vào **các ô được tô màu**.

Ví dụ sheet `products`:

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| **1** | product_id | product_name | category | unit_cost | unit_price | stock_qty |
| **2** | 101 | Dome Tent 2P | Shelter | 120.00 | 189.00 | 12 |
| **3** | 102 | Headlamp 300lm | Lighting | 18.50 | 34.90 | 40 |
| **4** | 103 | Water Filter | Water | 22.00 | 39.00 | 0 |

## 1. Công thức

Công thức bắt đầu bằng `=`. Không có dấu `=`, ô chỉ chứa chữ hoặc số.

```text
=E2-D2              lãi của một chiếc lều: 189.00 - 120.00 = 69
=E2*F2              doanh thu nếu bán hết số lều
=(E2-D2)/E2         biên lợi nhuận: (189 - 120) / 189 = 0.365
```

Toán tử: `+ - * /`, `^` (lũy thừa), `&` (nối chữ). Excel tính `^` trước, rồi `*` và `/`, rồi `+` và `-`. Dùng **dấu ngoặc** để đổi thứ tự: `=E2-D2/E2` khác với `=(E2-D2)/E2`.

## 2. Tham chiếu sang sheet khác

Đặt tên sheet và dấu `!` trước ô: `=products!E2`. Một **vùng** là hai ô nối bằng `:` — `products!E2:E4` là ba ô, `products!E:E` là cả cột (chữ ở header bị `SUM` bỏ qua).

## 3. Tham chiếu tương đối, tuyệt đối và hỗn hợp

Khi chép hoặc **kéo** công thức, Excel dịch các tham chiếu đi đúng số dòng, số cột đã dịch.

![Tham chiếu tương đối và tuyệt đối khi sao chép](/lessons/excel-essentials/references.svg)

| Tham chiếu | Kéo xuống một dòng | Kéo sang phải một cột |
|---|---|---|
| `A2` (tương đối) | `A3` | `B2` |
| `$A$2` (tuyệt đối) | `$A$2` | `$A$2` |
| `A$2` (khóa dòng) | `A$2` | `B$2` |
| `$A2` (khóa cột) | `$A3` | `$A2` |

`$` khóa phần đứng ngay sau nó. Các cách dùng thường gặp:

```text
=ROUND(products!E2*(1+settings!$A$2),2)     giá gồm VAT: ô thuế suất không bao giờ dịch
=products!E2/SUM(products!$E$2:$E$11)       tỷ trọng: vùng tổng không bao giờ dịch
=SUM(weekly_sales!$B$2:B2)                  lũy kế: điểm đầu cố định, điểm cuối di chuyển
```

Trên bảng tính web (giống Excel): gõ công thức ở dòng 2, nhấn Enter, chọn lại ô đó rồi kéo ô vuông nhỏ ở góc dưới bên phải (**fill handle**) xuống tới dòng cuối. Khi đang gõ một tham chiếu, phím **F4** trong Excel trên máy đổi lần lượt `A2 → $A$2 → A$2 → $A2`; trên web hãy tự gõ dấu `$`.

## 4. Các hàm cơ bản

| Hàm | Tác dụng | Ô trống | Ô chứa chữ |
|---|---|---|---|
| `SUM(vùng)` | cộng các số | bỏ qua | bỏ qua |
| `AVERAGE(vùng)` | trung bình các số | **bỏ qua** (không tính là 0) | bỏ qua |
| `MIN(vùng)`, `MAX(vùng)` | số nhỏ nhất / lớn nhất | bỏ qua | bỏ qua |
| `COUNT(vùng)` | đếm số ô chứa số | không đếm | không đếm |
| `COUNTA(vùng)` | đếm số ô không trống | không đếm | **có đếm** |
| `ROUND(x, n)` | làm tròn n chữ số thập phân; `n = -3` làm tròn tới hàng nghìn | | |
| `SUMPRODUCT(v1, v2)` | nhân theo từng dòng rồi cộng lại | | |

```text
=SUM(weekly_sales!B2:B9)
=ROUND(AVERAGE(products!E2:E11),2)
=SUMPRODUCT(products!F2:F11,products!D2:D11)    giá trị tồn kho = Σ số lượng × giá vốn
=ROUND(B2*settings!$B$2,-3)                     1,234,567 -> 1,235,000
```

Ô **trống** khác 0: `AVERAGE` của {100, trống, 200} là 150, còn `SUM(...)/3` ra 100.

## 5. Trung bình có trọng số và trung bình cộng

Giá vốn bình quân của một đơn vị tồn kho phải tính theo số lượng của từng sản phẩm:

```text
=SUMPRODUCT(products!F2:F11,products!D2:D11)/SUM(products!F2:F11)
```

`AVERAGE(products!D2:D11)` coi sản phẩm còn 1 đơn vị nặng ngang sản phẩm còn 500 đơn vị, nên trả lời một câu hỏi khác.

## 6. Các giá trị lỗi

| Lỗi | Nguyên nhân thường gặp |
|---|---|
| `#DIV/0!` | chia cho 0 hoặc cho ô trống |
| `#NAME?` | gõ sai tên hàm (`=SUMM(...)`) hoặc chữ không có ngoặc kép |
| `#REF!` | tham chiếu ra ngoài sheet (ví dụ chép công thức lên trên dòng 1) |
| `#VALUE!` | làm phép tính trên chữ (`="abc"*2`) |

![Các giá trị lỗi thường gặp và nguyên nhân](/lessons/excel-essentials/error-values.svg)

## 7. Cách chấm bài ở đây

- Chỉ các ô tô màu trên `Answer` được sửa; dòng 1 chứa nhãn cột.
- Bản xem trước tính lại ngay trên dữ liệu Test case 1. **Run** tính lại trên Test case 1-3, **Submit** chấm cả 3.
- 3 test case có cùng bố cục (cùng số dòng) nhưng khác giá trị, nên số gõ tay sẽ trượt: luôn tham chiếu ô.
- Test case *n* tập trung vào yêu cầu thứ *n* của đề ("Quy tắc được kiểm tra") và dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Một số bài có **hàm bắt buộc** (ví dụ `SUMPRODUCT`): đúng số nhưng không dùng hàm đó sẽ không được chấp nhận.
- Số được so sánh với sai số 0.000001: chỉ làm tròn khi đề yêu cầu.
