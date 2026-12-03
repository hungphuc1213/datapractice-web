# P(mua | xem khuyến mãi) và P(xem khuyến mãi | mua)

> Chủ đề: **Xác suất cơ bản** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Team growth của **ShopSphere** (hư cấu) hay nhầm hai con số: tỷ lệ mua của người đã xem khuyến mãi, và tỷ trọng người mua đã từng xem khuyến mãi. Hãy dựng bảng thể hiện cả hai.

## Dữ liệu

**`sessions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `session_id` | int | Mã phiên |
| `saw_promo` | int | 1 nếu phiên có thấy banner khuyến mãi, ngược lại 0 |
| `purchased` | int | 1 nếu phiên kết thúc bằng một lần mua, ngược lại 0 |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(sessions):
    ...
```

## Yêu cầu

- Mỗi nhóm một dòng: `group` = `'promo'` khi `saw_promo == 1`, ngược lại `'no_promo'`; thứ tự `no_promo` rồi `promo`.
- `p_purchase_given_group` = số lần mua trong nhóm / số phiên của nhóm.
- `share_of_purchases` = số lần mua trong nhóm / tổng số lần mua (đây là P(nhóm | mua)).
- Làm tròn hai xác suất **4 chữ số thập phân**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `group` | `no_promo` hoặc `promo` |
| 2 | `sessions` | Số phiên của nhóm |
| 3 | `purchases` | Số lần mua của nhóm |
| 4 | `p_purchase_given_group` | P(mua | nhóm), 4 chữ số |
| 5 | `share_of_purchases` | P(nhóm | mua), 4 chữ số |

**Sắp xếp:** `no_promo` rồi `promo`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| group | sessions | purchases | p_purchase_given_group | share_of_purchases |
|---|---|---|---|---|
| no_promo | 45 | 5 | 0.1111 | 0.7143 |
| promo | 15 | 2 | 0.1333 | 0.2857 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
