# Xem khuyến mãi và mua hàng có độc lập không?

> Chủ đề: **Xác suất cơ bản** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopHub** (hư cấu). Nếu việc mua không phụ thuộc vào việc thấy khuyến mãi thì P(mua | khuyến mãi) = P(mua). Hãy kiểm tra cho từng kênh bằng tỷ số lift.

## Dữ liệu

**`visits`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người dùng |
| `channel` | str | Kênh |
| `saw_promo` | int | 1 nếu người dùng thấy banner khuyến mãi |
| `purchased` | int | 1 nếu người dùng mua hàng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(visits):
    ...
```

## Yêu cầu

- Mỗi `channel` một dòng.
- `p_buy` = P(mua); `p_buy_given_promo` = P(mua | saw_promo = 1); cả hai **3 chữ số**.
- `lift` = p_buy_given_promo / p_buy tính từ giá trị chưa làm tròn, **2 chữ số**.
- `independent` = `'yes'` nếu |lift − 1| < 0.1, ngược lại `'no'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `p_buy` | P(mua) |
| 3 | `p_buy_given_promo` | P(mua | khuyến mãi) |
| 4 | `lift` | P(mua | khuyến mãi) / P(mua) |
| 5 | `independent` | 'yes' hoặc 'no' |

**Sắp xếp:** `channel` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| channel | p_buy | p_buy_given_promo | lift | independent |
|---|---|---|---|---|
| App | 0.233 | 0.2 | 0.86 | no |
| Email | 0.1 | 0.174 | 1.74 | no |
| Web | 0.183 | 0.222 | 1.21 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
