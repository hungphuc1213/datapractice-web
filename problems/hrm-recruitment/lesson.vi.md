# Phân tích tuyển dụng

Một tin tuyển dụng mang về 600 hồ sơ, cả team ăn mừng kỷ lục. Ba tháng sau, trong sáu người được nhận từ tin đó thì ba người đã nghỉ. Trong khi ấy, kênh nhân viên giới thiệu chỉ có vài chục hồ sơ, tuyển được năm người và cả năm vẫn đang làm việc.

Nhiều hồ sơ chưa chắc đã là tuyển tốt. Trong bài này, bạn học cách đọc phễu tuyển dụng, đo thời gian tuyển theo hai góc nhìn, và so sánh các nguồn tuyển dựa trên cả chi phí lẫn chất lượng.

## Phễu tuyển dụng

| Bước | Số người | Tỷ lệ đi tiếp |
|---|---|---|
| Ứng tuyển | 400 | |
| Sàng lọc | 120 | 30% |
| Phỏng vấn | 40 | 33% |
| Đề nghị nhận việc (offer) | 10 | 25% |
| Nhận việc | 8 | 80% |

![Phễu tuyển dụng](/lessons/hrm-recruitment/funnel.vi.svg)

Bốn bước đầu do công ty quyết định, còn bước cuối là do ứng viên. Tỷ lệ ứng viên nhận lời gọi là **offer acceptance rate**.

Giả sử tỷ lệ này giảm từ 80% xuống 50%, tức mười lời mời thì chỉ năm người đồng ý. Phản ứng thường thấy là đi tìm thêm ứng viên. Nhưng các bước trước đó vẫn ổn, ứng viên chỉ từ chối ở phút cuối, có thể vì lương thấp hoặc phải chờ ba tuần mới có câu trả lời. Sửa lời mời làm việc sẽ hiệu quả hơn nhiều.

Khi dựng phễu, bạn nên đi theo cùng một nhóm người. Hãy lấy những người nộp hồ sơ trong tháng 3 rồi theo họ qua mọi bước, kể cả khi họ nhận việc vào tháng 5. Nếu chia số người nhận việc trong tháng 5 cho số hồ sơ của tháng 5, bạn đang so hai nhóm khác nhau.

## Tuyển mất bao lâu?

| Chỉ số | Tính từ | Đến | Cho thấy |
|---|---|---|---|
| Time to fill | Ngày mở vị trí | Ngày nhận offer | Team phải làm việc với ghế trống bao lâu |
| Time to hire | Ngày ứng viên nộp hồ sơ | Ngày nhận offer | Bạn xử lý một ứng viên nhanh đến đâu |

![Time to fill và time to hire](/lessons/hrm-recruitment/clocks.vi.svg)

Ví dụ vị trí được mở ngày 1/3. Người được tuyển nộp hồ sơ ngày 20/3 và nhận lời ngày 10/4. **Time to fill** là 40 ngày, **time to hire** là 21 ngày. Quy trình xử lý khá nhanh, nhưng công ty mất 19 ngày mới có đúng người nộp hồ sơ. Vậy nên cải thiện tin tuyển dụng trước, phần phỏng vấn chưa cần thay đổi.

Bạn nên báo cáo số trung vị. Chỉ một vị trí chuyên gia mở 200 ngày cũng đủ làm lệch số trung bình của cả công ty.

Cũng cần nhớ là time to fill chỉ có ở những vị trí đã tuyển xong. Những vị trí khó nhất vẫn còn trống nên không xuất hiện trong con số này. Vì vậy, hãy ghi kèm một dòng như "còn 7 vị trí đang trống, lâu nhất 160 ngày".

## Nguồn tuyển nào hiệu quả?

```formula
Chi phí mỗi người tuyển được = (quảng cáo + phí headhunt + thời gian của team) ÷ số người tuyển được
```

| Nguồn | Ứng viên | Tuyển được | Chi phí | Chi phí mỗi người | Còn làm sau 6 tháng |
|---|---|---|---|---|---|
| Trang việc làm | 300 | 5 | 50 tr | 10 tr | 3 trên 5 |
| Giới thiệu | 30 | 4 | 16 tr | 4 tr | 4 trên 4 |
| Headhunt | 20 | 2 | 80 tr | 40 tr | 2 trên 2 |

Trang việc làm mang về nhiều ứng viên nhất, nhưng sau sáu tháng chỉ còn ba trên năm người. Nếu tính chi phí cho mỗi người ở lại, trang việc làm tốn 16,7 triệu, kênh giới thiệu 4 triệu và headhunt 40 triệu. Kênh giới thiệu rõ ràng đáng được đầu tư thêm.

Dù vậy, bốn người vẫn là một mẫu rất nhỏ. Bạn nên gom số liệu của cả năm trước khi quyết định ngừng một nguồn tuyển nào đó.

## Đo chất lượng tuyển dụng

Không có chỉ số nào đo được trọn vẹn chất lượng tuyển dụng, nên người ta thường kết hợp vài chỉ số đơn giản: tỷ lệ còn làm việc sau 6 hoặc 12 tháng, kết quả đánh giá sau thử việc, và thời gian đến khi làm việc độc lập.

Khi tính, bạn chỉ xét những người đã đủ thời gian. Người mới vào ba tuần thì chưa thể nói là có ở lại sáu tháng hay không.

```python
report = pd.Timestamp("2026-06-30")
mature = hires[hires["start_date"] <= report - pd.DateOffset(months=6)]
stayed = mature["leave_date"].isna() | (mature["leave_date"] >= mature["start_date"] + pd.DateOffset(months=6))
stayed.groupby(mature["source"]).mean()
```

> [!TRY]
>
> Báo cáo viết: "Time to fill giảm từ 45 xuống 28 ngày, chúng ta tuyển nhanh hơn." Trong cùng quý đó, 5 vị trí khó nhất vẫn trống, còn 9 vị trí dễ đã tuyển xong. Bạn trả lời thế nào?

> [!ANSWER]
>
> Con số giảm vì loại vị trí đã thay đổi. Quý trước có cả vị trí khó, quý này chỉ những vị trí dễ được tuyển xong và được tính. Năm vị trí đang trống hoàn toàn không xuất hiện.
>
> Muốn so sánh cho đúng, bạn so cùng loại vị trí ở cả hai quý, rồi ghi thêm số vị trí còn trống và thời gian trống của chúng.

## Tóm lại

Hãy theo một nhóm ứng viên đi hết phễu để biết họ rời đi ở bước nào. Time to fill cho biết công ty phải chờ bao lâu, còn time to hire cho biết quy trình nhanh hay chậm. Khi chọn nguồn tuyển, bạn nhìn vào những người ở lại, và đừng quên những vị trí vẫn còn trống.
