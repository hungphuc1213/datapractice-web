# Nền tảng LLM cho người làm phân tích

Sáng thứ Hai, Linh hỏi trợ lý AI: "Doanh thu tháng 5 của công ty là bao nhiêu?" Hai giây sau có câu trả lời là 4,2 tỷ đồng. Câu văn trôi chảy, con số cụ thể, chỉ có điều nó được bịa ra hoàn toàn, vì chưa ai kết nối trợ lý này với dữ liệu của công ty cả.

Bài này giải thích vì sao chuyện đó xảy ra. Khi hiểu mô hình ngôn ngữ hoạt động thế nào, bạn sẽ biết việc nào giao cho AI được, việc nào nên tự làm, và vì sao con số trong báo cáo luôn phải đến từ database.

## LLM thực sự làm gì?

Mô hình ngôn ngữ lớn (LLM) làm một việc khá đơn giản là viết tiếp văn bản. Nó đọc toàn bộ cuộc trò chuyện, chọn một mẩu chữ có khả năng đi tiếp, thêm vào, rồi lặp lại cho đến khi xong câu trả lời.

![Cách LLM tạo ra câu trả lời](/lessons/ai-llm-foundations/next-token.vi.svg)

Bạn cũng làm như vậy mỗi khi nghe ai đó nói "Thủ đô của nước Pháp là...". Chữ Paris bật ra ngay mà không cần tra cứu. Mô hình hoạt động tương tự, dựa trên những quy luật nó học được từ một lượng văn bản khổng lồ.

Giờ thử với câu "Doanh thu tháng 5 của chúng ta là...". Phần đi tiếp hợp lý nhất là một con số kèm đơn vị tiền, vì mô hình đã gặp hàng nghìn câu như thế. Nó chưa bao giờ thấy bảng bán hàng của bạn, nên nó tạo ra một con số trông đúng kiểu nhưng không có nguồn. Hiện tượng này gọi là **hallucination**. Điều khó chịu là số sai cũng được viết tự tin y như số đúng, nên bạn không thể dựa vào giọng văn để phán đoán.

Suốt khóa học, chúng ta sẽ làm việc theo một nguyên tắc: AI giúp bạn có bản nháp nhanh, còn bằng chứng thì lấy từ dữ liệu.

## Năm thuật ngữ bạn sẽ gặp mỗi ngày

| Thuật ngữ | Nghĩa là gì | Ảnh hưởng đến bạn thế nào |
|---|---|---|
| Token | Một mẩu chữ, thường là một phần của từ | Độ dài và giá tiền đều tính bằng token |
| Context window | Số token tối đa mô hình đọc được một lúc | Dán đoạn cần thiết, đừng dán cả file 300 trang |
| Temperature | Mức độ đa dạng khi chọn chữ | Thấp cho SQL và phân loại, cao hơn khi tìm ý tưởng |
| Knowledge cutoff | Thời điểm mà sau đó mô hình không học thêm gì | Quy định mới hay giá mới thì bạn phải tự đưa vào |
| System instructions | Chỉ dẫn cố định đặt trước tin nhắn của bạn | Chỗ phù hợp để ghi SQL dialect và định nghĩa chỉ số |

Token đáng chú ý nhất vì nó quyết định chi phí. Với tiếng Anh, có thể ước lượng khoảng 4 ký tự cho một token, nên một prompt dài 2.000 ký tự rơi vào khoảng 500 token. Tiếng Việt thường tốn hơn với cùng độ dài, do từ có dấu bị cắt thành nhiều mẩu nhỏ. Khi cần con số chính xác, bạn dùng công cụ đếm token của nhà cung cấp.

## Cùng một câu hỏi, hai câu trả lời khác nhau

Nếu nhờ AI viết cùng một query hai lần, bạn có thể nhận được hai phiên bản. Chuyện này bình thường, vì quá trình sinh chữ có yếu tố ngẫu nhiên. Hai query viết khác nhau vẫn có thể cùng đúng, hoặc cùng sai.

Vì vậy, so hai đoạn code với nhau không giúp được nhiều. Cách chắc hơn là chạy cả hai trên một bảng nhỏ mà bạn đã biết trước đáp án, rồi so kết quả.

## Hai cách dùng AI với dữ liệu

Bạn có thể hỏi thẳng mô hình một con số, hoặc nhờ nó viết code rồi để database tính. Hai cách nghe gần giống nhau nhưng độ tin cậy khác hẳn.

| | Mô hình tự trả lời | Mô hình viết code, công cụ chạy code |
|---|---|---|
| Ví dụ | "Trung bình của 500 số này là bao nhiêu?" | "Viết SQL tính trung bình" |
| Con số đến từ đâu | Chữ được dự đoán | Database |
| Lặp lại được không? | Không | Có, query được lưu lại |
| Dùng cho | Câu chữ, ý tưởng, giải thích | Mọi con số trong báo cáo |

![Mô hình tự trả lời và mô hình dùng database](/lessons/ai-llm-foundations/two-ways.vi.svg)

Với câu hỏi doanh thu của Linh, cách làm đúng là nhờ mô hình viết query, còn database trả về con số:

```sql
-- Mô hình viết nháp. Database mới là nơi tính ra con số.
SELECT date_trunc('month', order_date)::date AS month,
       SUM(amount) AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1
ORDER BY 1;
```

Lúc này doanh thu có nguồn, có định nghĩa rõ ràng (chỉ tính đơn `completed`), và đồng nghiệp nào cũng chạy lại được.

## Việc nào nên giao cho AI?

Trước khi giao một việc, bạn tự hỏi hai câu: mình có kiểm chứng nhanh được không, và nếu sai thì thiệt hại đến đâu?

| | Sai thì thiệt hại nhỏ | Sai thì thiệt hại lớn |
|---|---|---|
| Dễ kiểm chứng | Cứ giao: nháp SQL, regex, tiêu đề biểu đồ | Giao, rồi kiểm tra toàn bộ: query báo cáo tháng |
| Khó kiểm chứng | Dùng để lấy ý tưởng: liệt kê nguyên nhân có thể | Tự làm: duyệt khoản vay, ngừng hợp tác nhà cung cấp |

Hãy thử áp dụng cho một buổi sáng bình thường. Viết lại e-mail cho thân thiện hơn thì cứ giao, vì bạn đọc qua là biết ổn hay chưa. Viết SQL cho báo cáo ban giám đốc cũng giao được, nhưng phải kiểm tra đầy đủ trước khi gửi. Câu hỏi vì sao khách rời đi trong tháng 6 thì khó hơn: AI chỉ đưa ra được giả thuyết, bạn vẫn phải đi kiểm tra từng cái. Còn việc chọn nhân viên nào nghỉ việc thì không nên giao, vì hậu quả quá lớn và gần như không có cách nào kiểm chứng câu trả lời.

## Chi phí được tính ra sao?

Nhà cung cấp tính tiền riêng cho phần bạn gửi đi (input) và phần bạn nhận về (output), trong đó output thường đắt hơn.

```formula
Chi phí = input token × giá input + output token × giá output
```

Giả sử mỗi lần gọi bạn gửi 3.000 token và nhận 500 token, giá là 2 USD cho một triệu input token và 10 USD cho một triệu output token. Phần input tốn 3.000 × 2 / 1.000.000 = 0,006 USD, phần output tốn 500 × 10 / 1.000.000 = 0,005 USD, tổng cộng 0,011 USD.

Trong thực tế sẽ có những lần phải làm lại. Muốn biết chi phí thật, bạn lấy tổng tiền chia cho số câu trả lời dùng được, đừng chia cho số lần gọi.

> [!TRY]
>
> Bạn hỏi trợ lý: "Cửa hàng nào hoạt động tốt nhất quý trước?" và không đính kèm file nào. Trợ lý trả lời: "Cửa hàng B tốt nhất với mức tăng 12%, nhờ chương trình khách hàng thân thiết." Câu trả lời này có ba vấn đề, bạn tìm được mấy cái?

> [!ANSWER]
>
> Thứ nhất, câu trả lời không có nguồn. Bạn chưa gửi dữ liệu nên tên cửa hàng và con số 12% không thể đến từ công ty bạn. Thứ hai, "tốt nhất" chưa được định nghĩa: có thể là doanh thu, tăng trưởng hay lợi nhuận. Thứ ba, nguyên nhân cũng là đoán, vì không có gì nối chương trình thân thiết với mức tăng.
>
> Bạn nên hỏi lại như sau: "Viết query SQL xếp hạng cửa hàng theo tăng trưởng doanh thu, quý 2 so với quý 1. Các bảng gồm... Nếu thiếu định nghĩa thì hỏi lại tôi."

## Tóm lại

LLM dự đoán chữ tiếp theo chứ không tra cứu số liệu của bạn, nên câu trả lời trôi chảy vẫn có thể sai. Hãy để mô hình viết query và để database tính số. Giao cho AI những việc bạn kiểm chứng được, và giữ lại các quyết định về con người và tiền bạc.
