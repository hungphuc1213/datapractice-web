# AI workflow và capstone

Ba tháng sau khi cả phòng dùng AI, CFO hỏi: "Chúng ta được gì?" Team trả lời là mỗi tháng có 1.200 prompt. CFO hỏi tiếp: "Vậy tiết kiệm được bao nhiêu giờ, và bao nhiêu báo cáo phải làm lại?" Cả phòng im lặng vì không ai biết.

Ở chủ đề cuối này, bạn sẽ gom những gì đã học thành một quy trình làm việc rõ ràng: mỗi bước có người chịu trách nhiệm, định nghĩa chỉ số nằm ở một nơi, và giá trị mang lại đo được bằng giờ làm.

## Quy trình năm bước

| Bước | AI làm gì | Con người làm gì |
|---|---|---|
| 1. Đặt vấn đề | Gợi ý câu hỏi làm rõ | Chốt quyết định và định nghĩa |
| 2. Soạn nháp | Viết SQL, code, dàn ý | Cung cấp cấu trúc, grain, quy tắc |
| 3. Kiểm chứng | Đề xuất phép thử | Chạy phép thử, so với nguồn |
| 4. Diễn giải | Viết nháp tóm tắt | Kiểm tra từng nhận định, thêm bối cảnh |
| 5. Công bố | Định dạng, dịch | Ký tên và chịu trách nhiệm |

![Quy trình AI năm bước](/lessons/ai-workflow/workflow.vi.svg)

Hãy theo một yêu cầu cụ thể: "Tỷ lệ hoàn trả có đang xấu đi không?"

1. Khi đặt vấn đề, AI hỏi lại nên tính theo tháng giao hay tháng trả. Bạn chọn tháng giao, và chỉ lấy những tháng đã qua đủ 30 ngày.
2. Khi soạn nháp, bạn dùng mẫu prompt ở bài trước và nhận được một query có hai CTE.
3. Khi kiểm chứng, tổng đơn đã giao khớp với số của kho. Bạn tính tay thêm đơn 5512, kết quả cũng đúng.
4. Khi diễn giải, AI viết "hoàn trả tăng vọt". Bạn sửa lại thành "từ 11,8% lên 12,4% trong ba tháng".
5. Khi công bố, báo cáo ghi rõ định nghĩa, khoảng thời gian và tên bạn.

Tổng cộng mất 35 phút thay vì 90. Hai quyết định quan trọng nhất, chọn cách tính tháng và sửa câu kết luận, vẫn là của bạn.

## Để định nghĩa chỉ số ở một nơi

Hai người cùng hỏi AI về "khách hàng active" và nhận hai con số khác nhau, vì mỗi lần mô hình tự đoán một định nghĩa. Có ba cách để tránh chuyện này, tùy quy mô của team:

| Giải pháp | Là gì | Phù hợp với |
|---|---|---|
| File ngữ cảnh dùng chung | Một trang ghi bảng, chỉ số và các cái bẫy | Team nhỏ, bắt đầu ngay hôm nay |
| Semantic layer | Chỉ số được định nghĩa một lần trong nền tảng dữ liệu | Nhiều báo cáo, nhiều công cụ |
| RAG | Tìm tài liệu liên quan trước, rồi mô hình trả lời kèm nguồn | Quy định, tài liệu nội bộ |

Nếu chưa có gì, bạn có thể bắt đầu ngay hôm nay bằng một file định nghĩa dùng chung và dán vào prompt:

```prompt-good
Chỉ dùng các định nghĩa bên dưới. Nếu câu hỏi cần định nghĩa khác, hãy dừng lại và hỏi.
active_customer: có ít nhất 1 đơn hoàn tất trong 90 ngày gần nhất, không tính tài khoản thử nghiệm. Phụ trách: team CRM. Phiên bản 2026-05.
net_revenue: đơn hoàn tất trừ hoàn tiền, ghi vào tháng giao hàng. Phụ trách: Finance. Phiên bản 2026-03.

Câu hỏi: [câu hỏi]
Mở đầu câu trả lời bằng các định nghĩa đã dùng và phiên bản của chúng.
```

## Khi AI tự làm nhiều bước

**Agent** là dạng trợ lý có thể tự dùng công cụ qua nhiều bước, như đọc bảng, chạy query rồi viết báo cáo. Nó làm được nhiều việc hơn nên cũng cần giới hạn chặt hơn. Tối thiểu, bạn cho nó dùng tài khoản chỉ đọc, giới hạn số dòng và thời gian chạy, ghi log từng bước, và bắt nó dừng lại chờ duyệt trước những hành động không hoàn tác được.

Một điều dễ bị xem nhẹ là lỗi nhỏ cộng dồn rất nhanh. Giả sử mỗi bước đúng 95%, thì khả năng mười bước liên tiếp cùng đúng chỉ còn 0,95¹⁰, tức khoảng 60%. Vì vậy cần đặt phép kiểm tra xen giữa các bước, đừng để dồn hết về cuối.

## Việc nào cần người duyệt?

Một cách làm phổ biến là dựa vào mức tự tin của mô hình và số tiền liên quan:

```sql
CASE WHEN confidence < 0.60 THEN 'manual'
     WHEN confidence >= 0.90 AND amount < 5000000 THEN 'auto'
     ELSE 'review' END
```

`CASE` dừng ở điều kiện đúng đầu tiên nên thứ tự các dòng rất quan trọng. Thử với ba yêu cầu hoàn tiền:

| Yêu cầu | Confidence | Số tiền | Luồng xử lý | Lý do |
|---|---|---|---|---|
| A | 0,96 | 300.000 | auto | Tự tin và số tiền nhỏ |
| B | 0,97 | 12.000.000 | review | Tự tin nhưng số tiền lớn |
| C | 0,45 | 90.000 | manual | Mô hình không biết |

Yêu cầu B cho thấy ý đồ của quy tắc này: số tiền lớn luôn phải qua tay một người, dù mô hình tự tin đến đâu.

Bạn cũng nên kiểm tra xem mức tự tin 0,90 có thật sự đúng khoảng 90% hay không. Lấy golden set, lọc các ca có mức tự tin trên 0,90, rồi đếm xem bao nhiêu ca đúng.

## Đo giá trị thật

```formula
Thời gian tiết kiệm = làm thủ công − làm với AI − kiểm tra − làm lại
```

![Thời gian tiết kiệm ròng](/lessons/ai-workflow/net-time.vi.svg)

Ví dụ một việc làm tay mất 60 phút. Khi dùng AI, bạn mất 10 phút viết prompt, 15 phút kiểm tra và 5 phút sửa. Vậy thời gian tiết kiệm được là 30 phút, chứ không phải 50 phút như nhiều người vẫn tính.

| Chỉ số | Loại | Vì sao |
|---|---|---|
| Số giờ tiết kiệm ròng | Kết quả | Trả lời câu hỏi của CFO |
| Tỷ lệ việc phải làm lại | Chất lượng | Chỉ ra việc không hợp với AI |
| Số lỗi phát hiện sau công bố | Guardrail | Tốc độ không được đổi bằng niềm tin |
| Số prompt đã gửi | Vanity | Không nói lên giá trị |

Bạn nên tính riêng cho từng loại việc, vì con số chung có thể che mất chỗ AI đang làm mọi người chậm đi:

| Loại việc | Số việc mỗi tháng | Phút ròng mỗi việc | Giờ mỗi tháng |
|---|---|---|---|
| Nháp SQL | 80 | +25 | +33 |
| Viết tóm tắt | 60 | +10 | +10 |
| Nhận xét dự báo | 40 | −15 | −10 |

Cộng lại, team tiết kiệm 33 giờ mỗi tháng. Nếu ngừng dùng AI cho phần nhận xét dự báo, con số này sẽ là 43 giờ.

## Capstone

Trong bài tập cuối, bạn trả lời CFO bằng số liệu: loại việc nào nên tiếp tục dùng AI, loại nào nên dừng. Kèm theo đó là một đề xuất dài ba câu gửi ban điều hành. Câu đầu nói bạn đề xuất điều gì, câu thứ hai đưa ra hai con số ủng hộ, và câu cuối nêu điều cần kiểm tra tiếp, ai làm và khi nào xong.

> [!TRY]
>
> Một team dùng AI để trả lời e-mail khách hàng. Làm tay mất 8 phút một e-mail. Dùng AI mất 2 phút tạo nội dung và 3 phút đọc lại. Cứ mười e-mail có một cái phải viết lại từ đầu, mất 8 phút. Trung bình mỗi e-mail tiết kiệm được bao nhiêu?

> [!ANSWER]
>
> Thời gian trung bình khi dùng AI là 2 + 3 + 0,1 × 8 = 5,8 phút. Mỗi e-mail tiết kiệm 8 − 5,8 = 2,2 phút, khoảng 27%.
>
> Nếu bỏ bước đọc lại, nhìn trên giấy team tiết kiệm thêm được 3 phút. Đổi lại, cứ mười e-mail gửi đi thì có một cái không ổn đến tay khách.

## Tóm lại

AI soạn nháp, còn con người đặt định nghĩa, kiểm chứng và ký tên. Định nghĩa chỉ số nên nằm ở một nơi dùng chung. Đặt người duyệt ở những chỗ sai sót đắt giá nhất, và khi báo cáo hiệu quả, hãy tính số giờ còn lại sau khi đã trừ thời gian kiểm tra và làm lại.
