# Quy tắc cộng: tỷ lệ người dùng trả bằng thẻ hoặc ví điện tử

> Chủ đề: **Xác suất cơ bản** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **PayLink** (hư cấu). Slide gửi ban giám đốc ghi “người dùng thẻ + người dùng ví = độ phủ số”, nhưng nhiều người dùng cả hai. Hãy tính tỷ lệ thật sự đã dùng ít nhất một phương thức số.

## Dữ liệu

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | int | Người dùng |
| `month` | str | Tháng (YYYY-MM) |
| `used_card` | int | 1 nếu người dùng trả bằng thẻ trong tháng |
| `used_wallet` | int | 1 nếu người dùng trả bằng ví điện tử trong tháng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(payments):
    ...
```

## Yêu cầu

- Mỗi `month` một dòng; mỗi người dùng xuất hiện một lần mỗi tháng.
- `p_card`, `p_wallet`, `p_both` = tỷ lệ người dùng trả bằng thẻ, ví, và cả hai.
- `p_card_or_wallet` = P(thẻ) + P(ví) − P(cả hai).
- Làm tròn mọi xác suất **3 chữ số** (tính xong mới làm tròn).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Tháng |
| 2 | `p_card` | P(thẻ) |
| 3 | `p_wallet` | P(ví) |
| 4 | `p_both` | P(thẻ và ví) |
| 5 | `p_card_or_wallet` | P(thẻ hoặc ví) |

**Sắp xếp:** `month` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| month | p_card | p_wallet | p_both | p_card_or_wallet |
|---|---|---|---|---|
| 2026-01 | 0.3 | 0.475 | 0.2 | 0.575 |
| 2026-02 | 0.25 | 0.5 | 0.175 | 0.575 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
