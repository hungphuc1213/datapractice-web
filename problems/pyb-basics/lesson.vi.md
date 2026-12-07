# Python cơ bản: biến, kiểu dữ liệu & toán tử

Python là ngôn ngữ data analyst dùng nhiều nhất sau SQL. Trong khóa này bạn viết các **hàm** nhỏ nhận dữ liệu kinh doanh và trả về câu trả lời. Bài đầu tiên gồm các khối cơ bản: giá trị, biến, kiểu dữ liệu và phép tính.

## 1. Giá trị và biến

Biến là tên đặt cho một giá trị. `=` gán giá trị bên phải vào tên bên trái.

![Biến là tên trỏ tới giá trị](/lessons/pyb-basics/variables.svg)

```python
price = 45000        # int (số nguyên)
vat_rate = 0.08      # float (số thực)
shop = "BeanBox"     # str (chuỗi), đặt trong dấu nháy
is_open = True       # bool: True hoặc False
discount = None      # None: "không có giá trị"
```

Tên biến dùng chữ thường và dấu gạch dưới (`cost_per_cup`), không bắt đầu bằng số và phân biệt hoa thường (`Price` ≠ `price`).

## 2. Kiểu dữ liệu

Mỗi giá trị có một kiểu. Kiểm tra bằng `type()`:

| Giá trị | Kiểu | Ghi chú |
|---|---|---|
| `120` | `int` | số nguyên, độ lớn bất kỳ |
| `0.08`, `3.0` | `float` | số thực; có thể có sai số làm tròn rất nhỏ |
| `"120"` | `str` | chuỗi, kể cả khi trông giống số |
| `True` | `bool` | kết quả của phép so sánh |
| `None` | `NoneType` | giá trị bị thiếu |

**Chuyển kiểu:** `int("120")` → `120`, `float("0.5")` → `0.5`, `str(155)` → `"155"`. Dữ liệu xuất từ hệ thống thường lưu số dưới dạng chữ; `"120" + "35"` cho ra `"12035"`, không phải `155`.

## 3. Toán tử số học

| Toán tử | Ý nghĩa | Ví dụ | Kết quả |
|---|---|---|---|
| `+ - *` | cộng, trừ, nhân | `45000 * 3` | `135000` |
| `/` | chia (luôn ra float) | `7 / 2` | `3.5` |
| `//` | chia lấy phần nguyên | `7 // 2` | `3` |
| `%` | chia lấy dư | `7 % 2` | `1` |
| `**` | lũy thừa | `1.005 ** 12` | `1.0617...` |

![Phép chia, chia lấy nguyên và chia lấy dư](/lessons/pyb-basics/division.svg)

**Thứ tự ưu tiên** giống toán học: `**`, rồi `* / // %`, rồi `+ -`. Khi không chắc thì dùng ngoặc: `price * (1 - pct / 100)` khác với `price * 1 - pct / 100`.

## 4. Làm tròn

- `round(x)` làm tròn về số nguyên, `round(x, 2)` về 2 chữ số thập phân.
- `math.ceil(x)` luôn làm tròn **lên**, `math.floor(x)` luôn làm tròn **xuống** (thêm `import math` ở đầu).
- Làm tròn **kết quả cuối**, không làm tròn các bước trung gian, trừ khi đề yêu cầu.

```python
import math

round(37800.54)        # 37801
math.ceil(1250.3)      # 1251  -> "số ly cần bán để hòa vốn"
0.1 + 0.2              # 0.30000000000000004 (sai số của float)
```

## 5. Hàm trong một phút

Mỗi bài tập yêu cầu bạn hoàn thành một hàm:

```python
def order_total(price, qty):
    total = price * qty
    return total
```

- `def` bắt đầu hàm, các tên trong ngoặc là **tham số**.
- Các dòng thụt vào (4 khoảng trắng) là thân hàm.
- `return` trả kết quả về. Không có `return` thì hàm trả về `None`, kể cả khi bạn `print` gì đó.

## 6. Cách bài tập được chấm

Hệ thống gọi hàm của bạn với dữ liệu của Test case 1-3 (công khai) và một test ẩn, rồi so giá trị bạn **return** với đáp án. `"155000"` (chuỗi) và `155000` (số) là hai đáp án khác nhau.

## Ghi nhớ

- Biến là tên của giá trị; mỗi giá trị có một kiểu (`int`, `float`, `str`, `bool`, `None`).
- Chuyển chuỗi thành số bằng `int()` / `float()` trước khi tính.
- `//` và `%` tách một số lượng thành phần nguyên và phần dư.
- Dùng ngoặc để công thức rõ ràng, và chỉ làm tròn kết quả cuối.
- Luôn `return` câu trả lời.
