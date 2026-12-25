# Kênh nào tự hoàn vốn?

> Chủ đề: **Hiệu quả tăng trưởng và định giá** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Đội tăng trưởng có tiền cho thêm một kênh. Hãy so chi phí để có một khách, thời gian thu hồi và giá trị của khách đó.

## Dữ liệu

**`channels`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `channel` | str | Kênh |
| `spend` | int | Chi phí sales và marketing (nghìn VND) |
| `new_customers` | int | Số khách trả tiền mới |
| `arpa` | float | MRR trung bình mỗi tài khoản (nghìn VND), trống khi chưa có khách |
| `gross_margin_pct` | int | Biên lợi nhuận gộp theo % |
| `monthly_churn_pct` | float | Tỷ lệ khách rời đi mỗi tháng theo %, trống khi chưa có khách |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(channels):
    ...
```

## Yêu cầu

- `cac` = chi phí / số khách mới, `NaN` khi chưa có khách.
- `payback_months` = CAC / (ARPA × biên lợi nhuận gộp). `ltv` = ARPA × biên lợi nhuận gộp / churn tháng. `ltv_cac` = LTV / CAC.
- `advice`: chưa có khách → `No customers yet`; LTV/CAC ≥ 3 **và** payback ≤ 12 tháng → `Invest more`; LTV/CAC < 1 → `Stop`; còn lại `Improve first`. Dùng giá trị chưa làm tròn.
- Làm tròn `cac` và `ltv` 0 chữ số, `payback_months` 1 chữ số, `ltv_cac` 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `cac` | Chi phí cho mỗi khách mới |
| 3 | `payback_months` | Số tháng thu hồi chi phí |
| 4 | `ltv` | Giá trị vòng đời |
| 5 | `ltv_cac` | LTV / CAC |
| 6 | `advice` | Khuyến nghị |

**Sắp xếp:** `channel`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| channel | cac | payback_months | ltv | ltv_cac | advice |
|---|---|---|---|---|---|
| Ads | 5416 | 16.3 | 5738 | 1.06 | Improve first |
| Events | 9122 | 14.3 | 33663 | 3.69 | Improve first |
| Partner | 3136 | 7.6 | 24279 | 7.74 | Invest more |
| Podcast |  |  |  |  | No customers yet |
| Search | 1837 | 5.5 | 9623 | 5.24 | Invest more |
| Webinar | 2338 | 6.2 | 11775 | 5.04 | Invest more |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
