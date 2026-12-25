# Số dư bình quân ngày

> Chủ đề: **Ngân hàng kiếm tiền thế nào** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Tiền lãi được trả theo số dư bình quân ngày, không theo ngày cuối. Hệ thống chỉ lưu một dòng khi số dư **thay đổi**, nên phần lớn các ngày bị thiếu.

## Dữ liệu

**`balance_changes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account_id` | int | Tài khoản |
| `change_date` | datetime64 | Ngày thay đổi; mỗi tài khoản tối đa một dòng mỗi ngày |
| `balance` | int | Số dư cuối ngày đó; giữ nguyên đến lần thay đổi tiếp theo (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(balance_changes):
    ...
```

## Yêu cầu

- Dựng lại số dư của từng ngày từ **1 đến 30/6/2026**. Số dư ngày 1/6 lấy từ lần thay đổi cuối trong tháng 5.
- `average_balance` = trung bình của 30 số dư ngày, 0 chữ số; `month_end_balance` = số dư ngày 30/6.
- `interest` = `average_balance` × 2,4% × 30 / 365, 0 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `account_id` | Tài khoản |
| 2 | `average_balance` | Số dư bình quân ngày (VND) |
| 3 | `month_end_balance` | Số dư ngày 30/6 (VND) |
| 4 | `interest` | Tiền lãi tháng 6 (VND) |

**Sắp xếp:** `account_id` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| account_id | average_balance | month_end_balance | interest |
|---|---|---|---|
| 1 | 44900000 | 48000000 | 88570 |
| 2 | 18533333 | 16000000 | 36559 |
| 3 | 48833333 | 89000000 | 96329 |
| 4 | 43800000 | 39000000 | 86400 |
| 5 | 71433333 | 88000000 | 140910 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
