# Midnight census: đếm bệnh nhân lúc nửa đêm

> Chủ đề: **Giường bệnh và số ngày nằm viện** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Bệnh viện nào cũng đếm bệnh nhân lúc nửa đêm. Trước đây điều dưỡng đếm bằng tay. Hãy dựng lại con số này từ dữ liệu nhập viện cho hai tuần đầu tháng 6.

## Dữ liệu

**`stays`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `stay_id` | int | Đợt nằm viện |
| `ward` | str | Khoa |
| `admitted_on` | datetime64 | Ngày nhập viện |
| `discharged_on` | datetime64 | Ngày xuất viện, trống = còn nằm viện |

**`wards`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ward` | str | Khoa |
| `beds` | int | Số giường |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(stays, wards):
    ...
```

## Yêu cầu

- Mỗi khoa và mỗi ngày từ 2026-06-01 đến 2026-06-14 một dòng, kể cả ngày không có ai nhập viện.
- `census` = số bệnh nhân trong khoa vào **cuối** ngày: nhập viện vào hoặc trước ngày này và chưa xuất viện. Người xuất viện trong ngày thì đã rời khoa.
- `free_beds` = số giường − census. Số này có thể âm khi phải kê thêm giường.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `ward` | Khoa |
| 2 | `day` | Ngày |
| 3 | `admissions` | Số ca nhập viện |
| 4 | `discharges` | Số ca xuất viện |
| 5 | `census` | Số bệnh nhân lúc nửa đêm |
| 6 | `free_beds` | Số giường trống |

**Sắp xếp:** `ward`, rồi `day`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/28 dòng)

| ward | day | admissions | discharges | census | free_beds |
|---|---|---|---|---|---|
| Internal | 2026-06-01 | 3 | 4 | 10 | 20 |
| Internal | 2026-06-02 | 0 | 2 | 8 | 22 |
| Internal | 2026-06-03 | 3 | 2 | 9 | 21 |
| Internal | 2026-06-04 | 2 | 2 | 9 | 21 |
| Internal | 2026-06-05 | 0 | 0 | 9 | 21 |
| Internal | 2026-06-06 | 2 | 3 | 8 | 22 |
| Internal | 2026-06-07 | 1 | 1 | 8 | 22 |
| Internal | 2026-06-08 | 4 | 1 | 11 | 19 |
| Internal | 2026-06-09 | 3 | 1 | 13 | 17 |
| Internal | 2026-06-10 | 1 | 2 | 12 | 18 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
