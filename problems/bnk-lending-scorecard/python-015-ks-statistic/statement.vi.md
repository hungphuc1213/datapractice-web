# Chỉ số KS của scorecard

> Chủ đề: **Quyết định cho vay và scorecard** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Điểm tín dụng tách khách tốt và khách xấu tốt đến mức nào? Chỉ số KS trả lời bằng một con số: khoảng cách lớn nhất giữa hai đường cộng dồn.

## Dữ liệu

**`loans`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `loan_id` | int | Khoản vay |
| `score` | int | Điểm khi nộp hồ sơ, 350 đến 850 |
| `is_bad` | int | 1 = xấu sau 12 tháng |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(loans):
    ...
```

## Yêu cầu

- `band` = cận dưới của nhóm 50 điểm: 612 → 600, 650 → 650.
- Từ nhóm **thấp nhất** trở lên: `cum_bad_pct` = tỷ trọng cộng dồn trên mọi khoản **xấu**, `cum_good_pct` = tỷ trọng cộng dồn trên mọi khoản **tốt**, 2 chữ số.
- `gap` = `cum_bad_pct` − `cum_good_pct` (từ số chưa làm tròn), 2 chữ số. `is_ks` = `yes` ở nhóm có khoảng cách lớn nhất, còn lại `no`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `band` | Nhóm điểm |
| 2 | `loans` | Số khoản vay |
| 3 | `bad` | Số khoản xấu |
| 4 | `cum_bad_pct` | % xấu cộng dồn |
| 5 | `cum_good_pct` | % tốt cộng dồn |
| 6 | `gap` | Khoảng cách |
| 7 | `is_ks` | Khoảng cách lớn nhất? |

**Sắp xếp:** `band` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| band | loans | bad | cum_bad_pct | cum_good_pct | gap | is_ks |
|---|---|---|---|---|---|---|
| 450 | 2 | 2 | 10.53 | 0 | 10.53 | no |
| 500 | 6 | 2 | 21.05 | 5.13 | 15.92 | no |
| 550 | 21 | 9 | 68.42 | 20.51 | 47.91 | no |
| 600 | 18 | 4 | 89.47 | 38.46 | 51.01 | yes |
| 650 | 20 | 1 | 94.74 | 62.82 | 31.92 | no |
| 700 | 21 | 1 | 100 | 88.46 | 11.54 | no |
| 750 | 7 | 0 | 100 | 97.44 | 2.56 | no |
| 800 | 2 | 0 | 100 | 100 | 0 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
