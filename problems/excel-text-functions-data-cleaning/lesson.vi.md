# Hàm văn bản & làm sạch dữ liệu

Dữ liệu do người gõ luôn lộn xộn: thừa khoảng trắng, hoa thường lung tung, mã bị gói chung vào một trường, số bị lưu dạng chữ. Hãy làm sạch **bằng công thức ở các cột mới**: dữ liệu gốc giữ nguyên, và phần làm sạch chạy lại được với dữ liệu tháng sau.

## 1. Khoảng trắng và hoa thường

| Hàm | Kết quả với `"  an   NGUYEN "` |
|---|---|
| `TRIM(x)` | `"an NGUYEN"` — không còn khoảng trắng ở hai đầu, một khoảng trắng giữa các từ |
| `PROPER(x)` | viết hoa chữ đầu mỗi từ |
| `UPPER(x)` / `LOWER(x)` | toàn chữ hoa / toàn chữ thường |
| `SUBSTITUTE(x," ","")` | bỏ **mọi** khoảng trắng (email, số điện thoại) |

![Các hàm làm sạch chuỗi: trước và sau](/lessons/excel-text-functions-data-cleaning/text-cleaning.svg)

```text
=PROPER(TRIM(leads!B2))          "  an   NGUYEN " -> "An Nguyen"
=LOWER(SUBSTITUTE(leads!C2," ",""))
```

`TRIM` giữ một khoảng trắng giữa các từ, nên đúng cho tên nhưng sai cho email.

## 2. Trích theo vị trí

```text
=LEFT(chuỗi, n)        n ký tự đầu
=RIGHT(chuỗi, n)       n ký tự cuối
=MID(chuỗi, vị_trí, n) n ký tự từ vị trí cho trước
=LEN(chuỗi)            số ký tự
=FIND(cần_tìm, chuỗi)  vị trí của chuỗi cần tìm (phân biệt hoa thường; SEARCH thì không)
```

Mẫu thường gặp: từ đầu tiên là mọi thứ trước khoảng trắng đầu tiên:

```text
=LEFT(B2, FIND(" ", B2) - 1)
=MID(K2, FIND("#", K2) + 1, 5)          5 ký tự ngay sau dấu #
```

Đếm ký tự sẽ sai khi các phần có độ dài thay đổi (HN và HCM). Nên dựa vào dấu phân cách.

## 3. Trích theo dấu phân cách

![Trích các phần bằng dấu phân cách](/lessons/excel-text-functions-data-cleaning/delimiters.svg)

```text
=TEXTBEFORE(chuỗi, "-")              trước dấu "-" đầu tiên
=TEXTAFTER(chuỗi, "-")               sau dấu "-" đầu tiên
=TEXTAFTER(chuỗi, "-", -1)           sau dấu "-" CUỐI CÙNG
=TEXTBEFORE(TEXTAFTER(E2,"-"),"-")   giữa dấu "-" thứ 1 và thứ 2
```

Chuỗi key=value: `TEXTBEFORE(TEXTAFTER(ref,"source=")&"|","|")` — nối thêm dấu phân cách để vẫn chạy khi key nằm cuối.

## 4. Thay thế và nối chuỗi

```text
=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(D2," ",""),"-",""),".","")     bỏ 3 loại dấu phân cách
=A2&" <"&B2&">"                                                    nối bằng &
=TEXTJOIN(", ", TRUE, G2:I2)                                       nối một vùng, bỏ ô trống
```

## 5. Chữ lẽ ra phải là số

Hàm văn bản luôn trả về **chữ**. `"0042"` không phải 42 và `SUM` bỏ qua chữ. Đổi bằng `VALUE`, sau khi bỏ đơn vị và dấu phân cách hàng nghìn:

```text
=VALUE(TEXTAFTER(E2,"-",-1))                                  "0042" -> 42
=VALUE(SUBSTITUTE(SUBSTITUTE(F2," USD",""),",",""))           "1,250.50 USD" -> 1250.5
```

Nhưng số điện thoại và mã có số 0 ở đầu phải giữ dạng **chữ**: đổi sang số sẽ mất số 0.

## 6. Bản trùng

**Vùng mở rộng** đếm một giá trị đã xuất hiện bao nhiêu lần tính tới dòng hiện tại:

```text
=COUNTIF(leads!$C$2:C2, leads!C2)      1 ở lần nhập đầu, 2 ở lần thứ hai…
```

## 7. Danh sách kiểm tra khi làm sạch

1. Khoảng trắng: TRIM (tên) hoặc SUBSTITUTE (mã, email, số điện thoại).
2. Hoa thường: PROPER cho tên, LOWER cho email, UPPER cho mã.
3. Tách theo dấu phân cách, không đếm ký tự.
4. Đổi số bằng VALUE; giữ mã dạng chữ.
5. Xử lý ô trống và phần bị thiếu (`IF(x="",…)`, `IFERROR`).
6. Đánh dấu bản trùng thay vì xóa.
