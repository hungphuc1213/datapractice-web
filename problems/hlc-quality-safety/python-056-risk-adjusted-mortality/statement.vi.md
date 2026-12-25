# Bệnh viện có tỷ lệ tử vong cao nhất

> Chủ đề: **Chất lượng và an toàn người bệnh** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Một tờ báo xếp hạng theo tỷ lệ tử vong và bệnh viện trung tâm đứng cuối. Đây cũng là nơi nhận những ca nặng nhất của vùng. Hãy so mỗi bệnh viện với mức dự kiến theo chính nhóm bệnh nhân của họ.

## Dữ liệu

**`results`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `hospital` | str | Bệnh viện |
| `risk_group` | str | Mức nguy cơ khi nhập viện: Low, Medium hoặc High |
| `patients` | int | Số bệnh nhân |
| `deaths` | int | Số ca tử vong |

**`reference`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `risk_group` | str | Nhóm nguy cơ |
| `expected_rate` | float | Tỷ lệ tử vong của nhóm này trên mọi bệnh viện (0.04 = 4%) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(results, reference):
    ...
```

## Yêu cầu

- `crude_rate_pct` = số ca tử vong / số bệnh nhân × 100, 2 chữ số.
- `expected` = Σ số bệnh nhân × tỷ lệ dự kiến qua các nhóm nguy cơ, 2 chữ số.
- `oe_ratio` = số ca thực tế / số ca dự kiến (chưa làm tròn), 2 chữ số.
- `reading`: dưới 5 ca dự kiến → `Too few cases`; tỷ số trên 1.2 → `Higher than expected`; dưới 0.8 → `Lower than expected`; còn lại `As expected`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `hospital` | Bệnh viện |
| 2 | `patients` | Số bệnh nhân |
| 3 | `deaths` | Số ca tử vong thực tế |
| 4 | `crude_rate_pct` | Tỷ lệ tử vong thô |
| 5 | `expected` | Số ca tử vong dự kiến |
| 6 | `oe_ratio` | Thực tế / dự kiến |
| 7 | `reading` | Cách đọc |

**Sắp xếp:** `hospital`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| hospital | patients | deaths | crude_rate_pct | expected | oe_ratio | reading |
|---|---|---|---|---|---|---|
| Central | 323 | 23 | 7.12 | 28.82 | 0.8 | Lower than expected |
| Island | 35 | 1 | 2.86 | 1.19 | 0.84 | Too few cases |
| North | 362 | 14 | 3.87 | 8.84 | 1.58 | Higher than expected |
| South | 330 | 18 | 5.45 | 16.5 | 1.09 | As expected |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
