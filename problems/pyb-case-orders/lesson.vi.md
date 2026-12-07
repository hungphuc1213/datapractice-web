# Tổng hợp: case dữ liệu đơn hàng

Dữ liệu thật thường đến dưới dạng danh sách bản ghi: mỗi đơn là một dict. Trong case này bạn kết hợp mọi thứ của khóa học — chuỗi, điều kiện, vòng lặp, list, dict và hàm — trên 30-45 đơn hàng của NestNow, một shop đồ gia dụng.

## 1. Hình dạng dữ liệu

```python
orders = [
    {"order_id": "O0001", "customer": "K007", "city": " Hcm", "category": "kitchen",
     "product": "Rice Cooker", "qty": 1, "price": 890000, "status": "Completed ",
     "order_date": "2026-03-15"},
    ...
]
```

List các dict chính là hình dạng một dòng của bảng trong Python thuần; sau này pandas sẽ biến nó thành DataFrame. Đọc một trường bằng `o["price"]`.

## 2. Phương pháp cho mọi câu hỏi case

1. **Đọc câu hỏi hai lần** và viết ra định nghĩa của từng con số (đơn nào được tính? "doanh thu" là gì?).
2. **Làm sạch** các trường dùng để lọc hoặc gom nhóm: `strip()`, `lower()` / `upper()`.
3. **Lọc**: bỏ qua những gì không được tính (`continue`).
4. **Tích lũy**: tổng, số đếm, dict theo nhóm.
5. **Hoàn thiện**: chia, làm tròn, sắp xếp, chọn phần tử đứng đầu.
6. **Kiểm tra** trên ví dụ: kết quả có hợp lý không?

![Năm bước giải một câu hỏi case](/lessons/pyb-case-orders/case-method.svg)

## 3. Làm sạch trước khi so sánh

Trường nhập tay thường lộn xộn: `"Completed "`, `"completed"`, `"HCM"`, `" hcm"`. Chuẩn hóa một lần:

```python
status = o["status"].strip().lower()
city = o["city"].strip().upper()
```

## 4. Xử lý giá trị lỗi bằng try / except

Một số file xuất lưu giá dạng chữ, có `"n/a"` hoặc ô trống. `int("n/a")` gây `ValueError`, `int(None)` gây `TypeError`. Bắt các lỗi đó và chạy tiếp:

```python
total, bad = 0, 0
for o in orders:
    try:
        price = int(o["price"])
    except (ValueError, TypeError):
        bad += 1
        continue
    total += o["qty"] * price
```

Giữ khối `try` thật nhỏ (chỉ dòng có thể lỗi) và **đếm** những dòng bỏ qua: báo cáo nên nói rõ bao nhiêu dòng bị loại.

## 5. Nhóm, tháng và xếp hạng

```python
by_month = {}
for o in orders:
    month = o["order_date"][:7]                 # "2026-03"
    by_month[month] = by_month.get(month, 0) + o["qty"] * o["price"]

ranked = sorted(by_product.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
```

Ngày dạng ISO (`YYYY-MM-DD`) sắp đúng khi là chuỗi, nên sắp các khóa tháng sẽ ra đúng thứ tự thời gian.

## 6. Tỷ lệ cần đúng mẫu số

"Tỷ lệ trả hàng" = số đơn trả hàng / **tổng** số đơn, không phải / số đơn hoàn thành. AOV = doanh thu / số đơn **hoàn thành**. Phần lớn đáp án sai trong case đến từ sai mẫu số, không phải sai code.

![Chọn mẫu số cho một tỷ lệ](/lessons/pyb-case-orders/denominator.svg)

## 7. Một hàm, nhiều hàm phụ

```python
def best_key(totals):
    return sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
```

Hàm phụ này được dùng hai lần trong dashboard (thành phố đứng đầu và sản phẩm đứng đầu) và áp quy tắc khi bằng nhau ở một chỗ duy nhất.

## Ghi nhớ

- Bản ghi = list các dict; một vòng lặp có thể tính nhiều chỉ số cùng lúc.
- Làm sạch, lọc, tích lũy, hoàn thiện, kiểm tra.
- `try / except` bỏ qua dòng lỗi; luôn đếm chúng.
- Định nghĩa chính xác từng chỉ số, đặc biệt là mẫu số.
