# SCQA: tìm Complication

> Khóa: **Data Storytelling** · Chủ đề: **Cấu trúc câu chuyện: SCQA & Pyramid** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Green Basket, một công ty giao đồ tạp hóa giả lập ở năm khu vực. Bạn đang viết báo cáo tháng theo cấu trúc SCQA và cần phần Complication: khu vực nào vừa chưa đạt target vừa đang đi xuống?

## Dữ liệu

**`monthly_kpi`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month_start` | DATE | ngày đầu tháng |
| `region` | TEXT | khu vực |
| `revenue` | BIGINT | doanh thu (VND) |
| `target` | BIGINT | target doanh thu (VND) |

## Yêu cầu

- Chỉ xét tháng **gần nhất**. Theo khu vực: `attainment` = revenue / target × 100 (2 chữ số).
- `mom_change` = % thay đổi doanh thu so với tháng **liền trước** của cùng khu vực (2 chữ số).
- `verdict` = 'complication' khi attainment < 95 **và** doanh thu giảm so với tháng trước; 'watch' khi chỉ có attainment < 95; còn lại 'on track'.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | khu vực |
| 2 | `attainment` | % target đạt được |
| 3 | `mom_change` | % thay đổi so với tháng trước |
| 4 | `verdict` | 'complication', 'watch' hoặc 'on track' |

**Sắp xếp:** Theo `attainment` tăng dần, rồi `region` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| region | attainment | mom_change | verdict |
|---|---|---|---|
| North | 95 | 6.86 | on track |
| Mekong | 102.62 | -14.95 | on track |
| Central | 102.83 | -14.51 | on track |
| South | 105.19 | -6.63 | on track |
| Highlands | 106.74 | 9.36 | on track |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
