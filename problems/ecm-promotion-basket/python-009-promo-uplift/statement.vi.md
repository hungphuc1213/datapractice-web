# Uplift so với baseline theo thứ

> Chủ đề: **Khuyến mãi và giỏ hàng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Khuyến mãi chạy từ thứ Sáu 26 đến Chủ nhật 28/6/2026. Cuối tuần lúc nào cũng bán nhiều hơn, nên so với một ngày trung bình sẽ tô hồng chiến dịch.

## Dữ liệu

**`daily_sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store` | str | Cửa hàng |
| `sale_date` | datetime64 | Ngày, 1 đến 28/6/2026 |
| `units` | int | Số lượng bán |
| `promo` | str | 'yes' vào ngày khuyến mãi |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_sales):
    ...
```

## Yêu cầu

- Baseline của một ngày khuyến mãi = trung bình `units` của cùng cửa hàng vào **cùng thứ trong tuần**, chỉ dùng ngày **không** khuyến mãi.
- `baseline_units` và `promo_units` = tổng trên các ngày khuyến mãi; `incremental_units` = phần chênh lệch. Baseline và phần tăng thêm: 1 chữ số.
- `uplift_pct` = `incremental_units` / `baseline_units` × 100 (từ số chưa làm tròn), 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Cửa hàng |
| 2 | `promo_units` | Số bán ngày khuyến mãi |
| 3 | `baseline_units` | Dự kiến nếu không khuyến mãi |
| 4 | `incremental_units` | Số bán thêm |
| 5 | `uplift_pct` | Uplift (%) |

**Sắp xếp:** `store` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| store | promo_units | baseline_units | incremental_units | uplift_pct |
|---|---|---|---|---|
| Store A | 814 | 593.7 | 220.3 | 37.11 |
| Store B | 969 | 705 | 264 | 37.45 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
