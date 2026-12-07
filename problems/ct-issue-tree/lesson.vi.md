# Issue tree

Issue tree chia một vấn đề phức tạp thành các vấn đề nhỏ hơn, từng tầng một, đến khi mỗi lá là thứ bạn có thể trả lời bằng dữ liệu hoặc hành động.

## 1. Cấu trúc

```
Vấn đề chính
├── Vấn đề con 1
│   ├── Thành phần 1.1
│   └── Thành phần 1.2
└── Vấn đề con 2
    ├── Thành phần 2.1
    └── Thành phần 2.2
```

## 2. Hai loại logic

**Quan hệ dọc**: mỗi tầng dưới phải trả lời một cách logic câu hỏi mà tầng trên đặt ra. Nếu nút cha hỏi "vì sao chi phí tăng?", các nút con phải là lý do khiến chi phí tăng — không gì khác.

**Quan hệ ngang**: các mục cùng tầng phải:

- **Song song**: cùng mức chi tiết và cùng loại (toàn nguyên nhân, hoặc toàn hành động — không trộn lẫn).
- **ME**: không chồng lấn giữa các vấn đề con.
- **CE**: cộng lại bao phủ mọi nguyên nhân có thể.

## 3. Ví dụ: vì sao chi phí tuyển dụng tăng?

- Chi phí tuyển dụng = **số nhân viên mới** × **chi phí mỗi lần tuyển**
  - Số nhân viên mới
    - Để thay người nghỉ → mức hài lòng công việc giảm; tuyển lại sau đợt cắt giảm
    - Để phát triển công ty → doanh thu tăng gần đây; tuyển trước để đón đà tăng trưởng
  - Chi phí mỗi lần tuyển
    - Để thu hút ứng viên → thị trường lao động cạnh tranh hơn; vị trí cần kỹ năng hiếm hơn
    - Để chọn ứng viên → thay đổi chính sách (thêm vòng phỏng vấn); chuyển từ tuyển nội bộ sang thuê ngoài

![Một issue tree](/lessons/ct-issue-tree/issue-tree.svg)

Mỗi lá là một giả thuyết kèm cách kiểm tra bằng dữ liệu (tỷ lệ nghỉ việc, kế hoạch headcount, chi phí theo kênh, số vòng phỏng vấn mỗi lần tuyển).

## 4. Chia nhánh sao cho có ý nghĩa

MECE là cần nhưng chưa đủ.

- **2–5 nhánh mỗi tầng, lý tưởng là 3.** Chia khách thành bảy nhóm tuổi cách nhau 10 năm vẫn MECE nhưng không mang lại insight; online / mang đi / tại chỗ thì có.
- **Hạn chế "Other".** "Other" luôn giúp phân chia đạt CE, nhưng không giải thích được gì. Nếu "Other" lớn, hãy chia nó ra.
- Chọn cách chia tách được **các nguyên nhân khác nhau hoặc các hành động khác nhau**.

## 5. Cây chẩn đoán và cây giải pháp

| Cây chẩn đoán (tại sao?) | Cây giải pháp (làm thế nào?) |
|---|---|
| Gốc: "Vì sao lợi nhuận giảm?" | Gốc: "Làm sao tăng doanh thu TikTok Shop?" |
| Nhánh là nguyên nhân | Nhánh là phương án / đòn bẩy |
| Lá là giả thuyết kiểm chứng bằng dữ liệu | Lá là hành động đánh giá theo impact và effort |

Luồng thường gặp: dùng cây chẩn đoán để tìm nguyên nhân, rồi dùng cây giải pháp cho nguyên nhân đã được xác nhận.

## 6. Thực hành

Dựng cây giải pháp 3 tầng cho "Làm sao tăng doanh thu TikTok Shop?": bắt đầu bằng Doanh thu = Người mua × Số đơn mỗi người × AOV, hoặc chia theo ai trả tiền (người dùng / người bán), khu vực hay ngành hàng. Sau đó chọn 1–2 lá và tìm dữ liệu chứng minh chúng khả thi.

## Ghi nhớ

- Logic dọc: nút con trả lời câu hỏi của nút cha. Logic ngang: song song, ME, CE.
- 2–5 nhánh mỗi tầng; tránh nhánh "Other" lớn.
- Cây chẩn đoán hỏi tại sao; cây giải pháp hỏi làm thế nào.
