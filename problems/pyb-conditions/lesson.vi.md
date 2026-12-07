# Điều kiện & logic

Quy tắc kinh doanh chính là các điều kiện: miễn phí giao hàng khi vượt ngưỡng, hạng thành viên theo chi tiêu năm, đơn chỉ được duyệt khi đã thanh toán. Trong Python chúng được viết bằng `if`, `elif` và `else`.

## 1. Phép so sánh và giá trị bool

Phép so sánh trả về `True` hoặc `False`:

| Toán tử | Ý nghĩa |
|---|---|
| `==`, `!=` | bằng, khác (`=` là gán, `==` là so sánh) |
| `<`, `<=`, `>`, `>=` | nhỏ hơn / lớn hơn (hoặc bằng) |
| `in`, `not in` | thuộc về: `"HCM" in cities` |
| `is None` | kiểm tra giá trị bị thiếu |

Kết hợp bằng `and`, `or`, `not`. **`and` được tính trước `or`**, nên `paid and in_stock or backorder` nghĩa là `(paid and in_stock) or backorder`. Hãy viết đúng dấu ngoặc bạn muốn: `paid and (in_stock or backorder)`.

## 2. if / elif / else

![if / elif / else kiểm tra từ trên xuống](/lessons/pyb-conditions/if-elif-else.svg)

```python
if spend >= 10_000_000:
    tier = "Gold"
elif spend >= 5_000_000:
    tier = "Silver"
else:
    tier = "Member"
```

- Python kiểm các điều kiện **từ trên xuống và dừng ở điều kiện đúng đầu tiên**. Đặt ngưỡng chặt nhất lên đầu; nếu không mọi khách Gold sẽ dừng ở điều kiện Silver.
- Dấu `:` và thụt lề 4 khoảng trắng là bắt buộc.
- `elif` và `else` không bắt buộc. Hai câu `if` **riêng** đều được kiểm; một chuỗi `if/elif` chạy tối đa một nhánh.

```python
# phí cơ bản từ một chuỗi, phụ phí từ một if riêng
if zone == "inner":
    fee = 15000
elif zone == "outer":
    fee = 25000
else:
    fee = 40000
if weight > 3:
    fee += 10000
```

## 3. Giá trị biên

"Từ 300.000 đ" nghĩa là `>= 300000`; "trên 300.000 đ" nghĩa là `> 300000`. Test case luôn có giá trị đúng bằng ngưỡng, vì đó là chỗ lỗi `>` và `>=` lộ ra.

![Biên bao gồm và không bao gồm](/lessons/pyb-conditions/boundaries.svg)

## 4. Truthiness và None

Trong điều kiện, `0`, `0.0`, `""`, `[]`, `{}` và `None` được coi là sai. Điều này tiện lợi nhưng nguy hiểm với số:

```python
qty = 0
if not qty:          # đúng với 0 VÀ với None: 0 bị coi là "thiếu"
    ...
if qty is None:      # chỉ giá trị bị thiếu
    ...
```

Kiểm `None` trước bằng `is None`: so sánh `None < 0` sẽ gây lỗi `TypeError`.

## 5. Điều kiện một dòng

```python
fee = 0 if value >= 300000 else 30000
```

Dùng cho lựa chọn ngắn giữa hai giá trị; với ba nhánh trở lên, khối `if/elif/else` rõ ràng hơn.

## 6. Chọn phương án tốt nhất

Để chọn mức giảm lớn nhất trong nhiều quy tắc, bắt đầu với "tốt nhất hiện tại" rồi cập nhật bằng các `if` riêng:

```python
best_code, best = None, 0
if is_new and total >= 200_000 and 50_000 > best:
    best_code, best = "NEW50", 50_000
if items >= 5 and 30_000 > best:
    best_code, best = "MULTI", 30_000
```

## Ghi nhớ

- `if/elif` dừng ở điều kiện đúng đầu tiên: sắp ngưỡng từ chặt đến lỏng.
- Chú ý `>=` và `>` ở giá trị biên, dùng ngoặc với `and` / `or`.
- Dùng `is None` cho giá trị thiếu; `not x` cũng bắt cả số 0.
- Các `if` riêng cho quy tắc độc lập, chuỗi `if/elif` cho các trường hợp loại trừ nhau.
