# Rollout hay chờ? Quyết định A/B có guardrail metric

> Chủ đề: **A/B testing ứng dụng** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**PayLite** (hư cấu) muốn có đề xuất tự động trên dashboard thử nghiệm. Tỷ lệ chuyển đổi cao hơn là chưa đủ: tỷ lệ hoàn tiền là **guardrail metric** và không được xấu đi quá 10%.

## Dữ liệu

**`ab_daily`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | datetime64 | Ngày |
| `variant` | str | `'A'` hoặc `'B'` |
| `users` | int | Số người dùng tham gia trong ngày |
| `conversions` | int | Số người đã thanh toán |
| `refunds` | int | Số đơn đã thanh toán bị hoàn tiền sau đó |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(ab_daily):
    ...
```

## Yêu cầu

- Dùng tổng của mọi ngày: `cr` = conversions / users, `refund_rate` = refunds / conversions, cho từng biến thể.
- `z_stat` = thống kê z hai tỷ lệ (gộp) của tỷ lệ chuyển đổi B so với A (như bài trước).
- `decision` = `'rollout'` chỉ khi z_stat > 1.96 **và** refund_rate_b ≤ 1.10 × refund_rate_a; ngược lại `'hold'`.
- Làm tròn tỷ lệ **4** và z **3** chữ số thập phân. Trả về một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `cr_a` | Tỷ lệ chuyển đổi của A, 4 chữ số |
| 2 | `cr_b` | Tỷ lệ chuyển đổi của B, 4 chữ số |
| 3 | `z_stat` | Thống kê z gộp của B so với A, 3 chữ số |
| 4 | `refund_rate_a` | Hoàn tiền / chuyển đổi của A, 4 chữ số |
| 5 | `refund_rate_b` | Hoàn tiền / chuyển đổi của B, 4 chữ số |
| 6 | `decision` | `'rollout'` hoặc `'hold'` |

**Sắp xếp:** một dòng. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| cr_a | cr_b | z_stat | refund_rate_a | refund_rate_b | decision |
|---|---|---|---|---|---|
| 0.0413 | 0.0531 | 4.952 | 0.0599 | 0.1222 | hold |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
