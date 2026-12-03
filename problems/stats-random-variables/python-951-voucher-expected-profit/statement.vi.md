# Lợi nhuận kỳ vọng của từng chiến dịch voucher

> Chủ đề: **Biến ngẫu nhiên & phân phối thường gặp** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Team CRM của **ShopSphere** (hư cấu) phải chọn một chiến dịch voucher. Với mỗi chiến dịch, họ đã ước lượng xác suất của từng hành vi khách hàng và lợi nhuận tương ứng. Lợi nhuận trên mỗi khách là một biến ngẫu nhiên: hãy so các chiến dịch bằng **giá trị kỳ vọng** của nó.

## Dữ liệu

**`outcomes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `campaign` | str | Chiến dịch voucher |
| `outcome` | str | Hành vi của một khách được nhắm tới |
| `probability` | float | Xác suất của hành vi (tổng bằng 1 trong mỗi chiến dịch) |
| `profit` | float | Lợi nhuận trên mỗi khách với hành vi đó (nghìn đồng, có thể âm) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(outcomes):
    ...
```

## Yêu cầu

- `expected_profit` = Σ probability × profit trên các hành vi của chiến dịch, làm tròn **2 chữ số thập phân**.
- Giữ các hành vi lỗ: chúng là một phần của giá trị kỳ vọng.
- Sắp `expected_profit` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | Chiến dịch |
| 2 | `expected_profit` | Lợi nhuận kỳ vọng mỗi khách, 2 chữ số |

**Sắp xếp:** `expected_profit` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| campaign | expected_profit |
|---|---|
| Free shipping | 19.23 |
| Buy 1 get 1 | 2.98 |
| 10% off | 1.24 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
