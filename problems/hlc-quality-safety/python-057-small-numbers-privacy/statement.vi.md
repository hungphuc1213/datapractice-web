# Bảng số liệu bảo vệ người bệnh

> Chủ đề: **Chất lượng và an toàn người bệnh** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Thành phố cần bảng số bệnh nhân theo phường và chẩn đoán. Ở một phường nhỏ, ai cũng biết hai người bị động kinh là ai. Và nếu chỉ che một ô, bất kỳ ai cũng tính ngược được từ tổng.

## Dữ liệu

**`visits`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `patient_id` | str | Bệnh nhân (mã giả danh); một người có thể khám nhiều lần |
| `district` | str | Phường |
| `diagnosis` | str | Chẩn đoán |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(visits):
    ...
```

## Yêu cầu

- Đếm số bệnh nhân **khác nhau** theo phường và chẩn đoán. Cặp không có bệnh nhân thì không có dòng.
- `shown` là chữ: số đếm dưới 5 ghi là `<5`, các số khác giữ nguyên.
- Nếu một phường có **đúng một** ô `<5`, ghi thêm `hidden` cho số nhỏ nhất trong các ô còn lại (bằng nhau thì theo `diagnosis` A→Z). Nhờ vậy không thể tính ngược ô đầu từ tổng.
- `district_total` = tổng mọi số đếm thật của phường.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `district` | Phường |
| 2 | `diagnosis` | Chẩn đoán |
| 3 | `shown` | Con số được công bố, dạng chữ |
| 4 | `district_total` | Tổng của phường |

**Sắp xếp:** `district`, rồi `diagnosis`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/19 dòng)

| district | diagnosis | shown | district_total |
|---|---|---|---|
| An Phu | Asthma | hidden | 70 |
| An Phu | Diabetes | 21 | 70 |
| An Phu | Epilepsy | <5 | 70 |
| An Phu | Hypertension | 33 | 70 |
| Binh Minh | Asthma | 9 | 47 |
| Binh Minh | Diabetes | 10 | 47 |
| Binh Minh | Epilepsy | 7 | 47 |
| Binh Minh | Hypertension | 21 | 47 |
| Cam Ha | Asthma | <5 | 29 |
| Cam Ha | Diabetes | 10 | 29 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
