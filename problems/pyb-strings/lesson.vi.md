# Làm việc với chuỗi

Tên khách hàng, mã sản phẩm, email, địa chỉ: rất nhiều dữ liệu kinh doanh là văn bản. Làm sạch và định dạng chuỗi là một trong những việc analyst làm thường xuyên nhất.

## 1. Chuỗi, chỉ số và cắt chuỗi

Chuỗi là một dãy ký tự. Mỗi ký tự có vị trí (chỉ số) bắt đầu từ **0**; chỉ số âm đếm từ cuối.

![Chỉ số và cắt chuỗi](/lessons/pyb-strings/index-slice.svg)

```python
code = "HCM-00123-B"
code[0]      # 'H'
code[-1]     # 'B'
code[:3]     # 'HCM'      (từ đầu đến chỉ số 3, không lấy chỉ số 3)
code[4:9]    # '00123'
code[-3:]    # '3-B'      (3 ký tự cuối)
len(code)    # 11
```

Chuỗi là **bất biến**: các phương thức trả về chuỗi mới, không bao giờ sửa chuỗi gốc. Hãy viết `name = name.strip()` để giữ kết quả.

## 2. Các phương thức hay dùng

| Phương thức | Ví dụ | Kết quả |
|---|---|---|
| `.strip()` | `"  an  ".strip()` | `'an'` (bỏ khoảng trắng hai đầu) |
| `.lower()` / `.upper()` | `"HcM".upper()` | `'HCM'` |
| `.title()` | `"nguyen van an".title()` | `'Nguyen Van An'` |
| `.replace(a, b)` | `"1.250.000".replace(".", "")` | `'1250000'` |
| `.split(sep)` | `"HCM-001-B".split("-")` | `['HCM', '001', 'B']` |
| `sep.join(list)` | `" ".join(["An", "Le"])` | `'An Le'` |
| `.startswith(x)` | `"0912".startswith("09")` | `True` |
| `.count(x)` | `"ab ab".count("ab")` | `2` |
| `x in s` | `"@" in email` | `True` / `False` |

`.split()` **không có đối số** tách theo mọi cụm khoảng trắng và bỏ phần rỗng, nên `" ".join(name.split())` gộp nhiều khoảng trắng thành một.

## 3. Tạo chuỗi bằng f-string

Đặt `f` trước dấu nháy và viết biểu thức trong `{}`:

![Cấu tạo của một f-string](/lessons/pyb-strings/f-string.svg)

```python
name, qty, price = "Linen Shirt", 2, 390000
f"{name} x{qty}: {qty * price:,} đ"     # 'Linen Shirt x2: 780,000 đ'
f"{0.1234:.1%}"                           # '12.3%'
f"{3.14159:.2f}"                          # '3.14'
```

Định dạng sau dấu `:` — `,` là dấu phân cách hàng nghìn, `.2f` là hai chữ số thập phân, `.1%` là phần trăm với một chữ số thập phân.

## 4. Công thức làm sạch

```python
" ".join(raw.split()).title()       # tên: một khoảng trắng, viết hoa chữ đầu
email.strip().lower().split("@")[1] # tên miền của email
"*" * (len(p) - 3) + p[-3:]         # che số điện thoại, giữ 3 số cuối
text.lower().count("freeship")      # đếm từ khóa, không phân biệt hoa thường
```

## 5. Lỗi thường gặp

- Quên rằng phương thức trả về chuỗi mới (chỉ viết `name.strip()` thì không có tác dụng).
- So sánh chuỗi mà không chuẩn hóa hoa thường và khoảng trắng: `"Completed " != "completed"`.
- Nối số dưới dạng chuỗi: `"120" + "35"` là `"12035"`.
- Cắt chuỗi theo vị trí cố định khi các phần dài ngắn khác nhau (`"HN"` và `"HCM"`): nên dùng `split`.

## Ghi nhớ

- Chỉ số bắt đầu từ 0; `s[a:b]` không lấy `b`; chỉ số âm đếm từ cuối.
- `strip`, `lower/upper/title`, `split`, `join`, `replace` đủ cho hầu hết việc làm sạch.
- f-string tạo output dễ đọc; `{x:,}` và `{x:.1%}` định dạng số.
- Chuẩn hóa chuỗi trước khi so sánh hoặc gom nhóm.
