# Nhân sự và tỷ lệ nghỉ việc

"Công ty mình có bao nhiêu người?" HR nói 512, Finance nói 478, còn danh sách của IT ghi 530. Cả ba đều đúng: HR đếm hợp đồng, Finance đếm theo thời gian làm việc, IT đếm tài khoản.

Trước khi phân tích bất cứ điều gì về nhân sự, công ty cần thống nhất thế nào là một nhân viên. Bài này giúp bạn đếm số nhân viên vào một ngày bất kỳ, chọn đúng cách đếm cho từng mục đích, tính tỷ lệ nghỉ việc và tìm ra vì sao mọi người rời đi.

## Đếm nhân viên vào một ngày

**Headcount** luôn gắn với một ngày cụ thể, giống như số dư tài khoản ngân hàng. Một người được tính nếu đã vào làm trước hoặc đúng ngày đó và chưa nghỉ.

![Headcount tại một ngày](/lessons/hrm-workforce/snapshot.vi.svg)

```sql
SELECT department, COUNT(*) AS headcount
FROM employees
WHERE hire_date <= DATE '2026-03-31'
  AND (leave_date IS NULL OR leave_date > DATE '2026-03-31')
GROUP BY department;
```

Ví dụ khi đếm vào ngày 31/3:

| Nhân viên | Vào làm | Nghỉ | Có tính không? |
|---|---|---|---|
| Hoa | 2024-05-02 | | Có |
| Khoa | 2025-01-10 | 2026-03-31 | Không, 31/3 là ngày đầu tiên vắng mặt |
| Lam | 2026-04-01 | | Không, chưa vào làm |

Khoa là trường hợp dễ nhầm. Trong khóa này, `leave_date` là ngày đầu tiên nhân viên không còn làm việc. Ở công ty bạn, cột này có thể ghi ngày làm việc cuối cùng, khi đó phép so sánh phải đổi thành `>=`. Bạn chỉ cần hỏi HR một lần rồi ghi lại trong tài liệu.

Một lỗi khác rất hay gặp là dùng `WHERE leave_date IS NULL` cho mọi báo cáo. Điều kiện này cho ra nhân sự của hôm nay. Nếu bạn dùng nó để đếm nhân sự năm ngoái, những người đã nghỉ từ đó đến nay sẽ biến mất, và công ty trông nhỏ hơn thực tế.

## Khi nào dùng FTE?

**FTE** (full-time equivalent) đếm theo thời gian làm việc. Một người làm toàn thời gian, một người làm 50% và một người làm 60% là ba người, nhưng chỉ bằng 2,1 FTE.

Bạn dùng headcount khi cần đếm người, chẳng hạn để sắp chỗ ngồi hoặc tính tỷ lệ nghỉ việc. Khi nói về năng suất và chi phí, như doanh thu trên mỗi nhân viên, FTE sẽ công bằng hơn.

## Tỷ lệ nghỉ việc

```formula
Turnover = số người nghỉ trong kỳ ÷ headcount bình quân trong kỳ
```

Orion Tech có 480 nhân viên vào ngày 1/1. Trong năm có 60 người vào và 40 người nghỉ, nên đến 31/12 còn 500 người. Headcount bình quân là 490, vậy **turnover** bằng 40 / 490 = 8,2%.

Khi kỳ báo cáo ngắn, bạn nên quy ra năm để dễ so sánh. Ví dụ 12 người nghỉ trong một quý trên 490 người là 2,4%, tương đương khoảng 9,8% một năm. Hãy ghi rõ con số đang trình bày là theo quý hay theo năm.

Với team nhỏ, chỉ một người nghỉ cũng làm tỷ lệ tăng vọt, nên bạn ghi kèm số người cho dễ hình dung. Còn nếu nhân sự thay đổi nhiều theo mùa, hãy lấy bình quân của các tháng thay vì chỉ hai đầu kỳ.

## Ai nghỉ, và nghỉ khi nào?

| Loại | Ví dụ | Cho bạn biết điều gì |
|---|---|---|
| Tự nguyện (voluntary) | Nộp đơn xin nghỉ | Lương, quản lý, lộ trình |
| Không tự nguyện (involuntary) | Sa thải, hết hợp đồng | Quyết định của công ty |
| Đáng tiếc (regretted) | Một nhân viên giỏi xin nghỉ | Con số cần theo dõi nhất |

Ngoài lý do nghỉ, bạn nên xem người đó đã làm được bao lâu. Hãy tưởng tượng hai team cùng mất 10 trên 50 người, tức 20%. Ở team X, 8 trong 10 người nghỉ trong bốn tháng đầu, có lẽ vì công việc không giống những gì được hứa lúc phỏng vấn. Ở team Y, 7 trong 10 người đã làm hơn ba năm rồi chuyển sang đối thủ. Team X cần xem lại khâu tuyển dụng và hội nhập, còn team Y cần xem lại lương và lộ trình thăng tiến.

> [!TRY]
>
> Phòng Sales có 100 người vào tháng 1 và 100 người vào tháng 12, trong năm có 22 người nghỉ. Phòng Tech có 200 người vào tháng 1, 260 người vào tháng 12, có 23 người nghỉ. Một đồng nghiệp nói Tech có tỷ lệ nghỉ việc cao hơn vì có tới 23 người nghỉ. Bạn thấy sao?

> [!ANSWER]
>
> Turnover của Sales là 22 / 100 = 22%. Tech có bình quân 230 người nên turnover là 23 / 230 = 10%. Đồng nghiệp đã so số người nghỉ mà quên quy mô của hai phòng.
>
> Bước tiếp theo là tách 22 người nghỉ của Sales thành tự nguyện và không tự nguyện, rồi xem họ đã làm được bao lâu.

## Tóm lại

Headcount luôn đi kèm một ngày cụ thể. Dùng headcount để tính tỷ lệ nghỉ việc và dùng FTE để nói về năng suất. Con số turnover cho biết có vấn đề hay không, còn lý do nghỉ và thời gian gắn bó cho biết phải làm gì.
