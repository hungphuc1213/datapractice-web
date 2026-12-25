# Làm sạch dữ liệu và phân loại text

Một khảo sát thu về 5.000 câu trả lời. Riêng câu "Bạn sống ở thành phố nào?" đã có 214 cách viết khác nhau, còn ô góp ý thì chứa đủ thứ, từ một chữ "ok" đến cả trang than phiền. Làm tay sẽ mất chừng một tuần. Dùng AI chỉ mất một buổi chiều, với điều kiện sau đó bạn chỉ ra được mình đã thay đổi những gì.

Trong bài này, bạn sẽ học cách chọn công cụ cho từng việc làm sạch, viết prompt gán nhãn có kiểm soát, khử trùng lặp mà không làm mất khách thật, và lưu lại dấu vết để sau này còn giải thích được.

## Khi nào dùng quy tắc, khi nào dùng AI?

| Việc | Nên dùng | Vì sao |
|---|---|---|
| Xóa khoảng trắng, đổi hoa thường, đọc ngày | Quy tắc | Cùng đầu vào thì cùng đầu ra, miễn phí |
| Quy 30 cách viết đã biết về một thành phố | Bảng mapping | Ai cũng đọc và sửa được |
| Gán nhãn bình luận tự do | AI, rồi kiểm tra | Ý nghĩa không viết thành quy tắc được |
| Điền thu nhập bị thiếu | Không dùng cái nào | Giá trị bịa ra không phải là dữ liệu |

Thứ tự hợp lý là dùng quy tắc trước, bảng mapping sau, và chỉ giao cho AI phần còn lại. Bạn vừa đỡ tốn tiền, vừa có ít kết quả phải kiểm tra lại hơn.

![Quy tắc trước, AI sau](/lessons/ai-data-cleaning/rules-first.vi.svg)

Quay lại với 214 cách viết tên thành phố. Chỉ cần `trim` và `lower` là còn 90. Một bảng mapping cho các cách viết phổ biến xử lý được 4.850 câu trả lời. Còn 150 câu cuối thì giao cho AI kèm danh sách tên chuẩn. Trong số này, 20 câu vẫn mang nhãn "Unknown", và như vậy là đúng, vì không phải câu trả lời nào cũng đủ thông tin.

## Viết prompt gán nhãn

![Từ text tự do đến nhãn chuẩn](/lessons/ai-data-cleaning/label-flow.vi.svg)

Khi nhờ AI phân loại bình luận, bạn cần liệt kê nhãn cố định, định nghĩa từng nhãn, và chỉ rõ phải làm gì khi không chắc.

```prompt-good
Việc cần làm: gán đúng một nhãn cho mỗi bình luận.
Các nhãn:
- Delivery: giao trễ, thất lạc hoặc hư hỏng khi vận chuyển
- Product: chất lượng, kích cỡ, màu sắc, mùi
- Payment: giá, voucher, hoàn tiền
- Other: những chuyện khác
- Unclear: có hai vấn đề, nói mỉa, hoặc quá ít chữ
Quy tắc: chỉ dùng các nhãn này. Chép lại những từ đã quyết định nhãn. Nếu phân vân, chọn Unclear.
Đầu ra: bảng gồm id | label | evidence

Bình luận:
101 | "giao trễ 4 ngày nhưng màu đẹp"
102 | "voucher không dùng được"
103 | "tuyệt, như mọi khi..."
```

```ai
101 | Delivery | "giao trễ 4 ngày"
102 | Payment  | "voucher không dùng được"
103 | Unclear  | "tuyệt, như mọi khi..."
```

Bạn nhìn dòng 101. Bình luận này vừa chê vừa khen, và mô hình chọn Delivery dù quy tắc ghi là Unclear. Bạn phát hiện được là nhờ cột evidence, nơi mô hình phải chép lại những từ nó dựa vào. Từ đây bạn có thể sửa nhãn, hoặc bổ sung quy tắc rằng lời khen không tính là một vấn đề.

Phần định nghĩa đáng để bạn dành thời gian nhất. Nếu chỉ ghi "Payment", mô hình sẽ không biết hoàn tiền thuộc về Payment hay Delivery. Mỗi nhãn một dòng định nghĩa cải thiện kết quả nhiều hơn hẳn một đoạn mở đầu dài.

## Kiểm tra một mẫu trước khi gán nhãn toàn bộ

Trước khi chạy cho cả 5.000 bình luận, hãy thử trên một mẫu nhỏ:

1. Lấy ngẫu nhiên 100 bình luận, đừng lấy 100 dòng đầu.
2. Tự gán nhãn mà không nhìn nhãn của AI.
3. So hai cột nhãn và đọc từng chỗ khác nhau.
4. Sửa định nghĩa, rồi thử lại trên những bình luận mới.

Giả sử AI trùng với bạn 88 trên 100 bình luận. Khi đọc 12 chỗ lệch, bạn thấy 9 cái đều là bình luận về hoàn tiền bị gán thành Delivery. Vậy là một định nghĩa viết thiếu đã gây ra ba phần tư số lỗi, và đó là chỗ nên sửa đầu tiên.

## Chuẩn hóa mà không làm mất dòng

```sql
SELECT r.raw_city,
       COALESCE(m.clean_city, 'Unknown') AS city,
       COUNT(*) AS answers
FROM responses r
LEFT JOIN city_map m ON m.raw_key = LOWER(TRIM(r.raw_city))
GROUP BY 1, 2
ORDER BY answers DESC;
```

Query này dùng `LEFT JOIN` để giữ lại cả những giá trị chưa có trong bảng mapping. Nếu dùng inner join, chúng sẽ biến mất mà không ai hay. Các giá trị đó hiện thành "Unknown", nên bạn đo được tỷ trọng: dưới 2% thường chấp nhận được, còn 20% thì phải bổ sung bảng mapping.

Trước khi chạy, bạn nhớ kiểm tra `raw_key` trong `city_map` là duy nhất. Nếu khóa này bị lặp, câu trả lời của khách cũng lặp theo.

## Khử trùng lặp an toàn

Hai dòng cùng tên chưa chắc là cùng một người. Bạn cần chọn khóa để nhận diện, sau đó mới quyết định giữ dòng nào.

```sql
WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY LOWER(TRIM(email))
        ORDER BY updated_at DESC, customer_id DESC) AS rn
    FROM customers
    WHERE NULLIF(TRIM(email), '') IS NOT NULL
)
SELECT * FROM ranked WHERE rn = 1;
```

> [!WARNING] Cẩn thận với khóa trống
>
> Những khách không có e-mail đều có chung một khóa trống. Nếu để lẫn vào phép khử trùng lặp, 300 người sẽ chỉ còn lại một. Hãy tách các dòng không có khóa ra xử lý riêng và giữ chúng lại.

Việc chọn dòng nào để giữ cũng cần suy nghĩ. Ví dụ có hai dòng cùng e-mail `an@example.com`: dòng cập nhật năm 2024 có số điện thoại, dòng cập nhật năm 2026 thì không. Giữ dòng mới nhất sẽ mất số điện thoại. Trong trường hợp này bạn nên quyết định theo từng trường, và ghi lại lý do.

## Lưu lại dấu vết

| raw_value | clean_value | method | checked_by | date |
|---|---|---|---|---|
| hcm | Ho Chi Minh City | mapping v3 | | 2026-07-02 |
| "giao trễ 4 ngày..." | Delivery | AI, prompt v5 | Linh | 2026-07-02 |

Sớm muộn cũng có người hỏi ai đã đổi giá trị này và vì sao. Nhờ các cột trên, bạn trả lời được ngay. Hãy giữ nguyên cột gốc, đánh số phiên bản cho prompt, và đếm số dòng trước với sau khi làm sạch. Phần chênh lệch nào cũng phải giải thích được.

> [!TRY]
>
> Với mỗi trường hợp sau, bạn chọn quy tắc, bảng mapping, AI, hay không làm gì cả?
>
> 1. `"15/6/26"` và `"2026-06-15"`
> 2. `"sg"`, `"Saigon"`, `"SÀI GÒN"`
> 3. "Với giá đó thì chắc cũng tạm"
> 4. Ô tuổi bị trống

> [!ANSWER]
>
> 1. Dùng quy tắc. Nhưng trước hết phải biết hệ thống ghi ngày trước hay tháng trước, vì 5/6/26 có thể là 5 tháng 6 hoặc 6 tháng 5.
> 2. Dùng quy tắc để xử lý hoa thường và khoảng trắng, sau đó dùng bảng mapping.
> 3. Dùng AI, có sẵn nhãn Unclear vì ý của câu này khá mơ hồ.
> 4. Không làm gì. Để trống và báo cáo tỷ lệ thiếu tuổi.

## Tóm lại

Bắt đầu bằng quy tắc, tiếp theo là bảng mapping, rồi mới đến AI. Prompt gán nhãn cần nhãn cố định, định nghĩa rõ, bằng chứng và một nhãn cho trường hợp phân vân. Luôn tự kiểm tra một mẫu ngẫu nhiên, và đừng để mất dòng nào mà bạn không biết lý do.
