# Xu hướng eNPS kèm ghi chú trung thực

> Chủ đề: **Gắn kết và nghỉ việc** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Ban lãnh đạo so sánh hai đợt khảo sát. Có điểm phải giữ kín, và có điểm chỉ trông khá hơn vì một nửa team không trả lời.

## Dữ liệu

**`answers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `year` | int | 2025 hoặc 2026 |
| `team` | str | Team |
| `score` | int | 0 đến 10 |

**`teams`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `team` | str | Team |
| `employees` | int | Số nhân viên năm 2026 |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(answers, teams):
    ...
```

## Yêu cầu

- eNPS = % điểm 9–10 trừ % điểm 0–6, 1 chữ số. `NaN` khi team có dưới 5 câu trả lời trong năm đó.
- `change` = 2026 − 2025 từ giá trị chưa làm tròn, 1 chữ số.
- `response_2026_pct` = số câu trả lời năm 2026 / số nhân viên × 100, 1 chữ số.
- `note`: `hidden, fewer than 5 answers` khi điểm 2026 bị ẩn; nếu không, `low response, compare with care` khi dưới 50%; còn lại để chuỗi rỗng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `team` | Team |
| 2 | `enps_2025` | eNPS 2025 |
| 3 | `enps_2026` | eNPS 2026 |
| 4 | `change` | Thay đổi |
| 5 | `response_2026_pct` | Tỷ lệ phản hồi |
| 6 | `note` | Ghi chú hoặc chuỗi rỗng |

**Sắp xếp:** `team` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| team | enps_2025 | enps_2026 | change | response_2026_pct | note |
|---|---|---|---|---|---|
| Backend | 45.5 | 47.6 | 2.2 | 75 |  |
| Design | 11.1 |  |  | 9.4 | hidden, fewer than 5 answers |
| Sales | 0 | -19.2 | -19.2 | 92.9 |  |
| Support | -65.2 | 0 | 65.2 | 39.3 | low response, compare with care |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
