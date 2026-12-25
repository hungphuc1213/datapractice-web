# scripts/authoring/ai_coach.py
"""What surrounds the AI draft in the exercises of AI for Data Analyst (owner request 2026-12-25: learners must
understand how to work through them).

Per problem: the short request that produced the draft (statement), two folded hints (statement), and the sentence
that would have prevented the bug (editorial). gen_ai_course.py inserts them with `coach`.
"""

from __future__ import annotations

from pathlib import Path

# slug: (ask, hint 1, hint 2, sentence missing from the request), each as (en, vi)
COACH: dict[str, tuple[tuple[str, str], tuple[str, str], tuple[str, str], tuple[str, str]]] = {
    "sql-801-ai-pilot-cost": (
        ("Write a SQL query for the token cost and the success rate of each team.",
         "Viết SQL tính chi phí token và tỷ lệ thành công của từng team."),
        ("Run the draft and compare it with the example output. Only the `cost` column differs, so the other columns can stay as they are.",
         "Chạy thử bản nháp rồi so với kết quả mẫu. Chỉ cột `cost` bị lệch, nên các cột còn lại không cần sửa."),
        ("The `token_prices` table has two price columns. How many of them does the draft use?",
         "Bảng `token_prices` có hai cột giá. Bản nháp đang dùng mấy cột?"),
        ("token_prices holds two prices per 1,000,000 tokens: input_price for input tokens and output_price for output tokens. Failed calls are charged too.",
         "token_prices có hai mức giá cho 1.000.000 token: input_price cho input token và output_price cho output token. Cuộc gọi lỗi vẫn bị tính tiền."),
    ),
    "sql-802-prompt-version-test": (
        ("Compare the accuracy of the three prompt versions in prompt_runs.",
         "So sánh độ chính xác của ba phiên bản prompt trong bảng prompt_runs."),
        ("The `cases` column is right, the others are not. If a question was run three times, how many times does the draft count it in `correct`?",
         "Cột `cases` đã đúng, các cột số còn lại thì chưa. Nếu một câu hỏi được chạy ba lần, bản nháp tính nó mấy lần trong cột `correct`?"),
        ("In a CTE, number the runs with `ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC)`. Row 1 is the last run: keep only that one before you count.",
         "Trong một CTE, đánh số các lần chạy bằng `ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC)`. Dòng số 1 chính là lần chạy cuối, bạn chỉ giữ dòng đó rồi mới đếm."),
        ("A question can be run several times with the same version. Score only the run with the highest run_no for each case_id and prompt_version.",
         "Một câu hỏi có thể được chạy nhiều lần với cùng phiên bản. Chỉ chấm lần chạy có run_no lớn nhất của mỗi cặp case_id và prompt_version."),
    ),
    "sql-803-fan-out-join": (
        ("Give me the number of orders, the ordered value and the paid amount per channel.",
         "Tính số đơn, giá trị đặt hàng và số tiền đã thanh toán theo từng kênh."),
        ("Take one order with 2 items and 3 payments. How many rows does it have after the two joins, and what does `SUM` do with them?",
         "Lấy một đơn có 2 item và 3 lần thanh toán. Sau hai phép join, đơn này nằm trên mấy dòng, và `SUM` sẽ cộng ra sao?"),
        ("Write two CTEs, one for `order_items` and one for `payments`, each with `GROUP BY order_id`. Both then have one row per order and can be joined to `orders` safely.",
         "Viết hai CTE, một cho `order_items`, một cho `payments`, mỗi cái `GROUP BY order_id`. Khi đó mỗi đơn chỉ còn một dòng và join vào `orders` sẽ an toàn."),
        ("An order can have several rows in order_items and several rows in payments. Aggregate each table to one row per order before joining.",
         "Một đơn có thể có nhiều dòng trong order_items và nhiều dòng trong payments. Gộp mỗi bảng về một dòng cho mỗi đơn rồi mới join."),
    ),
    "sql-804-missing-stores": (
        ("Report completed orders and revenue per store. Use a LEFT JOIN so that no store is lost.",
         "Báo cáo số đơn hoàn tất và doanh thu theo cửa hàng. Nhớ dùng LEFT JOIN để không mất cửa hàng nào."),
        ("Count the rows: the draft returns fewer stores than the `stores` table holds. For a store without orders, what is `o.status`, and what does `WHERE` do with that row?",
         "Đếm số dòng: bản nháp trả về ít cửa hàng hơn bảng `stores`. Với cửa hàng không có đơn, `o.status` mang giá trị gì, và `WHERE` xử lý dòng đó thế nào?"),
        ("Move the condition on `status` from `WHERE` into the `ON` of the `LEFT JOIN`. The rest of the query can stay.",
         "Chuyển điều kiện về `status` từ `WHERE` lên phần `ON` của `LEFT JOIN`. Phần còn lại của query giữ nguyên."),
        ("A store without a completed order must still appear, with 0. Put the status condition in ON, not in WHERE.",
         "Cửa hàng không có đơn hoàn tất vẫn phải xuất hiện, với số 0. Đặt điều kiện status trong ON, không đặt trong WHERE."),
    ),
    "sql-805-last-day-of-month": (
        ("Total payments per method for the reporting period.",
         "Tính tổng tiền theo phương thức thanh toán trong kỳ báo cáo."),
        ("`end_date` is a DATE, so in a comparison it means 00:00 on that day. Does a payment made at 15:00 on the last day pass the `BETWEEN`?",
         "`end_date` là kiểu DATE, nên khi so sánh nó được hiểu là 00:00 của ngày đó. Một giao dịch lúc 15:00 ngày cuối kỳ có lọt qua `BETWEEN` không?"),
        ("Replace `BETWEEN` with two conditions: `>=` the first day and `<` the day after the last day. In PostgreSQL, a DATE plus 1 is the next day.",
         "Thay `BETWEEN` bằng hai điều kiện: `>=` ngày đầu kỳ và `<` ngày liền sau ngày cuối kỳ. Trong PostgreSQL, lấy một DATE cộng 1 là ra ngày hôm sau."),
        ("paid_at is a timestamp with a time of day. Take everything from the start of start_date to the end of end_date, with >= and <.",
         "paid_at là timestamp có cả giờ phút. Lấy từ đầu ngày start_date đến hết ngày end_date, viết bằng >= và <."),
    ),
    "sql-806-ai-label-standardise": (
        ("Count the tickets per approved label by joining tickets with label_map.",
         "Đếm số ticket theo nhãn chuẩn, nối bảng tickets với label_map."),
        ("Add up the `tickets` column of the draft and compare it with the number of rows in the `tickets` table. Which tickets have disappeared?",
         "Cộng cột `tickets` của bản nháp rồi so với số dòng của bảng `tickets`. Những ticket nào đã biến mất?"),
        ("Keep every ticket with a `LEFT JOIN`, then use `COALESCE` to turn a missing `clean_label` into `'Needs review'`, in `SELECT` and in `GROUP BY`.",
         "Giữ lại mọi ticket bằng `LEFT JOIN`, sau đó dùng `COALESCE` để đổi `clean_label` bị thiếu thành `'Needs review'`, cả ở `SELECT` lẫn `GROUP BY`."),
        ("A label that is empty or not in label_map counts as 'Needs review'. The total number of tickets must not change.",
         "Nhãn bị trống hoặc không có trong label_map thì tính vào 'Needs review'. Tổng số ticket phải giữ nguyên."),
    ),
    "sql-807-safe-deduplication": (
        ("Write SQL that removes duplicate customers by e-mail and keeps the latest record.",
         "Viết SQL khử trùng lặp khách hàng theo e-mail, giữ bản ghi mới nhất."),
        ("There are two mistakes. The draft shows a cleaned e-mail, but which column does `PARTITION BY` use? And in which group do all the customers without an e-mail end up?",
         "Bản nháp có hai lỗi. Nó hiển thị e-mail đã chuẩn hóa, nhưng `PARTITION BY` đang dùng cột nào? Và những khách không có e-mail thì rơi vào nhóm nào?"),
        ("Clean the e-mail in a first CTE, then `PARTITION BY` the cleaned column. In the last `WHERE`, also keep the rows whose `email_key` is NULL.",
         "Chuẩn hóa e-mail trong CTE đầu tiên, rồi `PARTITION BY` theo cột đã chuẩn hóa. Ở `WHERE` cuối, giữ thêm các dòng có `email_key` là NULL."),
        ("Two e-mails that differ only by capitals or spaces are the same customer. Records without an e-mail cannot be compared: keep all of them.",
         "Hai e-mail chỉ khác chữ hoa hay khoảng trắng là cùng một khách. Bản ghi không có e-mail thì không so sánh được, hãy giữ lại tất cả."),
    ),
    "sql-808-verify-ai-claim": (
        ("Compare conversion before and after for each device and add a Total row.",
         "So sánh conversion trước và sau theo từng thiết bị, thêm một dòng Total."),
        ("The device rows are right, only `Total` differs. Which function does the draft use to compute it?",
         "Các dòng thiết bị đã đúng, chỉ có dòng `Total` bị lệch. Bản nháp đang dùng hàm nào để tính dòng này?"),
        ("First add up `sessions` and `orders` of all devices (a `UNION ALL` that adds a `'Total'` device), and only then divide.",
         "Cộng `sessions` và `orders` của mọi thiết bị trước (dùng `UNION ALL` để thêm một thiết bị tên `'Total'`), sau đó mới chia."),
        ("The Total row is the sum of orders divided by the sum of sessions, never the average of the device rates.",
         "Dòng Total bằng tổng orders chia tổng sessions, không lấy trung bình tỷ lệ của các thiết bị."),
    ),
    "sql-809-change-drivers": (
        ("Compute how much each category contributes to the revenue change between the two quarters.",
         "Tính mức đóng góp của từng category vào thay đổi doanh thu giữa hai quý."),
        ("Compare the number of rows with the example output. Which categories are missing, and in which quarter were they sold?",
         "So số dòng với kết quả mẫu. Những category nào bị thiếu, và chúng được bán ở quý nào?"),
        ("The table does not have to be joined to itself. Group by `category`, take each quarter with `SUM(revenue) FILTER (WHERE quarter = ...)` and wrap it in `COALESCE(..., 0)`. A `FULL JOIN` works as well.",
         "Không cần join bảng với chính nó. Bạn `GROUP BY category`, lấy doanh thu từng quý bằng `SUM(revenue) FILTER (WHERE quarter = ...)` rồi bọc trong `COALESCE(..., 0)`. Dùng `FULL JOIN` cũng được."),
        ("Some categories were sold in only one of the two quarters. Keep them all and count the missing quarter as 0.",
         "Có category chỉ bán ở một trong hai quý. Hãy giữ lại tất cả, quý không có dữ liệu thì tính là 0."),
    ),
    "sql-810-precision-recall": (
        ("Compute precision and recall for each label of the classifier.",
         "Tính precision và recall cho từng nhãn của bộ phân loại."),
        ("The example output has one label more than the draft. In which column of `golden_set` can you find that label?",
         "Kết quả mẫu nhiều hơn bản nháp một nhãn. Nhãn đó nằm ở cột nào của bảng `golden_set`?"),
        ("The list of labels must come from both columns: combine `human_label` and `ai_label` with `UNION`. The counting below it is already right.",
         "Danh sách nhãn phải lấy từ cả hai cột: ghép `human_label` và `ai_label` bằng `UNION`. Phần đếm phía dưới đã đúng, không cần sửa."),
        ("Take the list of labels from human_label and ai_label together, so that a label the model never predicts still has a row.",
         "Lấy danh sách nhãn từ cả human_label và ai_label, để nhãn mà mô hình chưa từng dự đoán vẫn có một dòng."),
    ),
    "sql-811-reconcile-ai-report": (
        ("Check the revenue in ai_report against the orders table, per channel.",
         "Đối chiếu doanh thu trong ai_report với bảng orders theo từng kênh."),
        ("The draft starts `FROM ai_report`. How could a channel that the report forgot ever show up?",
         "Bản nháp bắt đầu bằng `FROM ai_report`. Một kênh mà báo cáo bỏ quên thì làm sao xuất hiện được?"),
        ("Use a `FULL JOIN`, take the channel name from whichever side has it with `COALESCE`, and add a `CASE` branch for `'missing in report'`.",
         "Dùng `FULL JOIN`, lấy tên kênh từ bên nào có bằng `COALESCE`, và thêm một nhánh `CASE` cho `'missing in report'`."),
        ("List the channels that exist on one side only as well: missing in the report, or not in the source.",
         "Liệt kê cả những kênh chỉ có ở một bên: báo cáo thiếu, hoặc nguồn không có."),
    ),
    "sql-812-small-group-suppression": (
        ("Average spending per customer by city, and hide the small groups.",
         "Tính chi tiêu trung bình mỗi khách theo thành phố, ẩn các nhóm nhỏ."),
        ("Find the city whose `is_suppressed` differs from the example output. What does the draft count before it compares with `min_customers`?",
         "Tìm thành phố có `is_suppressed` khác với kết quả mẫu. Bản nháp đang đếm cái gì để so với `min_customers`?"),
        ("The rule is about people, not purchases. Use `COUNT(DISTINCT p.customer_id)` in both places: `avg_spend` and `is_suppressed`.",
         "Quy định tính theo số người, không theo số lần mua. Dùng `COUNT(DISTINCT p.customer_id)` ở cả hai chỗ: `avg_spend` và `is_suppressed`."),
        ("A small group has fewer than min_customers different customers. Count customers, not purchases.",
         "Nhóm nhỏ là nhóm có số khách hàng khác nhau ít hơn min_customers. Đếm số khách, không đếm số lần mua."),
    ),
    "sql-813-human-in-the-loop": (
        ("Split the refund requests into auto, review and manual with routing_rules, and give the error rate.",
         "Chia các yêu cầu hoàn tiền thành auto, review, manual theo routing_rules và tính tỷ lệ sai."),
        ("`CASE` stops at the first condition that is true. Take a request with confidence 0.97 and a very large amount: which route does the draft give it?",
         "`CASE` dừng ở điều kiện đúng đầu tiên. Thử một yêu cầu có confidence 0,97 và số tiền rất lớn: bản nháp đưa nó vào luồng nào?"),
        ("Test `confidence < review_min` first ('manual'). Then 'auto' needs both conditions: enough confidence and a small amount. Everything else is 'review'.",
         "Xét `confidence < review_min` trước tiên ('manual'). Sau đó 'auto' phải đủ cả hai điều kiện: đủ tự tin và số tiền nhỏ. Còn lại là 'review'."),
        ("From review_amount upwards a person always decides, even at high confidence. Below review_min the route is always manual.",
         "Từ mức review_amount trở lên luôn cần người duyệt, dù confidence cao. Dưới review_min thì luôn là manual."),
    ),
    "sql-814-ai-assistant-roi": (
        ("Compute the hours and the value the AI assistant saves per type of task.",
         "Tính số giờ và giá trị mà trợ lý AI tiết kiệm được theo từng loại công việc."),
        ("What is `60 - 20 - NULL`? And what does `SUM` do with such a row? Look at the tasks where `rework_min` is empty.",
         "`60 - 20 - NULL` ra bao nhiêu? Và `SUM` làm gì với dòng đó? Hãy nhìn vào những việc có `rework_min` để trống."),
        ("Write `COALESCE(rework_min, 0)` inside the subtraction. Leave `COUNT(s.rework_min)` alone: it correctly counts only the tasks that were redone.",
         "Viết `COALESCE(rework_min, 0)` trong phép trừ. Giữ nguyên `COUNT(s.rework_min)`, vì nó đang đếm đúng những việc phải làm lại."),
        ("rework_min is NULL when nothing had to be redone: count it as 0.",
         "rework_min là NULL khi không phải làm lại, hãy tính là 0."),
    ),
}

BRIEF = {
    "en": ("You were in a hurry and sent the AI assistant one sentence:\n\n```prompt-bad\n{ask}\n```\n\n"
           "The query it wrote is already in the editor. It runs without an error, but **the result is not right yet**. "
           "Find the mistake and repair it. You do not have to start again from zero."),
    "vi": ("Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:\n\n```prompt-bad\n{ask}\n```\n\n"
           "Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. "
           "Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu."),
}
HINTS = {"en": ("## Need a hint?", "Hint 1", "Hint 2 (close to the answer)", "## Notes"),
         "vi": ("## Cần gợi ý?", "Gợi ý 1", "Gợi ý 2 (gần với đáp án)", "## Lưu ý")}
BETTER = {
    "en": ("## A better request next time", "The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:", "## Reference query"),
    "vi": ("## Lần sau nên hỏi AI thế nào?", "Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:", "## Query tham khảo"),
}


def brief(slug: str, lang: str) -> str:
    return BRIEF[lang].format(ask=COACH[slug][0][lang == "vi"])


def coach(folder: Path) -> None:
    """Add the hints to both statements and the better request to both editorials (once)."""
    ask, h1, h2, missing = COACH[folder.name]
    for lang, suffix in (("en", ""), ("vi", ".vi")):
        k = lang == "vi"
        title, one, two, before = HINTS[lang]
        path = folder / f"statement{suffix}.md"
        text = path.read_text(encoding="utf-8")
        assert text.count(f"\n{before}\n") == 1 and title not in text, path
        block = f"{title}\n\n> [!HINT] {one}\n>\n> {h1[k]}\n\n> [!HINT] {two}\n>\n> {h2[k]}\n\n"
        path.write_text(text.replace(f"\n{before}\n", f"\n{block}{before}\n"), encoding="utf-8", newline="\n")

        title, why, before = BETTER[lang]
        path = folder / f"editorial{suffix}.md"
        text = path.read_text(encoding="utf-8")
        assert text.count(f"{before}\n") == 1 and title not in text, path
        block = f"{title}\n\n{why}\n\n```prompt-good\n{ask[k]}\n{missing[k]}\n```\n\n"
        text = text.replace(f"{before}\n", f"{block}{before}\n")
        if k:  # the buttons are called "Chạy thử" and "Nộp bài" on the Vietnamese site
            text = text.replace("**Run** trên dữ liệu mẫu và **Submit**", "bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**")
        path.write_text(text, encoding="utf-8", newline="\n")
