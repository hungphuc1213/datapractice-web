# Bước yếu nhất của quy trình onboarding

> Chủ đề: **Activation và mức độ sử dụng** · Độ khó: **trung bình** · Công cụ: **Excel (công thức)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Ba đội phụ trách ba bước của onboarding. Mỗi tuần, cuộc họp sản phẩm hỏi đội nào cần hành động trước.

## Dữ liệu

**Sheet `weeks`** — 6 tuần ở dòng 2-7

| Cột | Tên | Kiểu | Mô tả |
|---|---|---|---|
| A | `week` | văn bản | Tuần đăng ký |
| B | `signups` | số (nguyên) | Số đăng ký |
| C | `created_project` | số (nguyên) | Đã tạo dự án |
| D | `invited_team` | số (nguyên) | Đã mời thêm đồng đội |
| E | `active_day_7` | số (nguyên) | Vẫn hoạt động vào ngày 7 |

## Sheet Answer

Điền công thức vào các ô được tô màu **A2:F7** trên sheet `Answer`. Dòng 1 đã có sẵn nhãn cột. Mỗi dòng của `weeks` một dòng đáp án; `week` là tham chiếu tới `weeks!A2`, `weeks!A3`…

## Yêu cầu

- `create_rate`, `invite_rate` và `return_rate` so mỗi bước với bước **liền trước**.
- `activation_rate` so bước cuối với số đăng ký.
- `weakest_step` ghi tên bước có tỷ lệ thấp nhất trong ba bước.

## Kết quả

Bảng đáp án (vùng A1:F7), đúng tên và thứ tự cột:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week` | Tuần |
| 2 | `create_rate` | đã tạo dự án ÷ số đăng ký |
| 3 | `invite_rate` | đã mời ÷ đã tạo dự án |
| 4 | `return_rate` | hoạt động ngày 7 ÷ đã mời |
| 5 | `activation_rate` | hoạt động ngày 7 ÷ số đăng ký |
| 6 | `weakest_step` | `Create project`, `Invite team` hoặc `Come back` |

**Thứ tự dòng:** Các dòng theo đúng thứ tự của sheet dữ liệu (dòng 2 của Answer = dòng 2 dữ liệu).

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| week | create_rate | invite_rate | return_rate | activation_rate | weakest_step |
|---|---|---|---|---|---|
| W23 | 0.791541 | 0.522901 | 0.693431 | 0.287009 | Invite team |
| W24 | 0.807317 | 0.570997 | 0.730159 | 0.336585 | Invite team |
| W25 | 0.807339 | 0.482955 | 0.411765 | 0.16055 | Come back |
| W26 | 0.515544 | 0.668342 | 0.714286 | 0.246114 | Create project |
| W27 | 0.769874 | 0.581522 | 0.700935 | 0.313808 | Invite team |
| W28 | 0.819549 | 0.637615 | 0.568345 | 0.296992 | Come back |

## Ghi chú

- Có 3 test case, cùng bố cục (cùng số dòng) nhưng khác giá trị; công thức của bạn được tính lại trên cả 3. Test case *n* tập trung vào yêu cầu thứ *n* ở trên, dữ liệu của nó được chọn để lộ lỗi thường gặp của yêu cầu đó.
- Hãy tham chiếu ô thay vì gõ số: số gõ tay chỉ khớp được một bộ dữ liệu.
- Số được so sánh với sai số 0.000001; chỉ làm tròn khi đề yêu cầu (hàm `ROUND`).
