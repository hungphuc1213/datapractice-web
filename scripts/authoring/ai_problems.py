# scripts/authoring/ai_problems.py
"""AI for Data Analyst course, SQL problems sql-801 … sql-814. All data invented.

Every problem starts from a query "drafted by an AI assistant": it runs, but at least one number is wrong. The draft is
the editor's starter and also the first wrong solution (so submitting it unchanged is graded WA).
"""

from __future__ import annotations

from datetime import date, datetime, timedelta

from ai_coach import brief
from kpi_problems import pick, ri
from sql_authoring import S, W, sql

DRAFTS: dict[str, str] = {}  # slug -> draft, written into starter.sql by gen_ai_course.py


def A(num, tail, title, title_vi, difficulty, ctx, ctx_vi, tables, make, req, req_vi, out, solution, draft, bug, bug_vi,
      approach, approach_vi, insight, insight_vi, tags, sort, sort_vi, more=()) -> S:
    slug = f"sql-{num}-{tail}"
    p = S(num, tail, title, title_vi, difficulty, f"{ctx}\n\n{brief(slug, 'en')}", f"{ctx_vi}\n\n{brief(slug, 'vi')}", tables, make, req, req_vi, out,
          sql(solution), [W("ai_draft", bug, bug_vi, sql(draft)), *[W(n, e, v, sql(q)) for n, e, v, q in more]],
          approach, approach_vi, insight, insight_vi, tags=["ai", *tags], sort_en=sort, sort_vi=sort_vi)
    DRAFTS[p.slug] = p.wrongs[0].sql
    return p


# ------------------------------------------------------------------ 1. LLM fundamentals
def _requests(rng, t):
    rows = []
    for i in range(1, ri(rng, 26, 40)):
        team = pick(rng, ["Finance", "Marketing", "Operations"])
        ok = rng.random() > 0.18
        rows.append((i, team, ri(rng, 400, 9000), ri(rng, 50, 1800) if ok else ri(rng, 0, 60), "success" if ok else "failed"))
    return {"ai_requests": rows, "token_prices": [(ri(rng, 20, 60) * 1000, ri(rng, 90, 260) * 1000)]}


P801 = A(
    "801", "ai-pilot-cost", "What Does the AI Pilot Cost?", "Chi phí thử nghiệm AI là bao nhiêu?", "easy",
    "Kite Commerce, a fictional online retailer, let three teams try an AI model through an API for one month. The provider charges "
    "input tokens and output tokens at different prices, and failed calls are charged too. Finance wants the cost per team.",
    "Kite Commerce, một nhà bán lẻ online giả lập, cho ba team dùng thử một mô hình AI qua API trong một tháng. Nhà cung cấp tính giá "
    "input token và output token khác nhau, và cuộc gọi lỗi vẫn bị tính tiền. Finance cần chi phí theo từng team.",
    {"ai_requests": [("request_id", "INTEGER", "one API call", "một lần gọi API"), ("team", "TEXT", "team that sent it", "team gửi yêu cầu"),
                     ("input_tokens", "INTEGER", "tokens sent to the model", "số token gửi vào mô hình"),
                     ("output_tokens", "INTEGER", "tokens written by the model", "số token mô hình sinh ra"),
                     ("status", "TEXT", "'success' or 'failed'", "'success' hoặc 'failed'")],
     "token_prices": [("input_price", "BIGINT", "VND per 1,000,000 input tokens (one row)", "VND cho 1.000.000 input token (bảng một dòng)"),
                      ("output_price", "BIGINT", "VND per 1,000,000 output tokens", "VND cho 1.000.000 output token")]},
    _requests,
    ["Per `team`: `requests` = all calls, successful or not.", "`success_rate` = successful calls / all calls × 100 (2 decimals).",
     "`cost` = (input tokens × `input_price` + output tokens × `output_price`) / 1,000,000 over **all** calls (2 decimals)."],
    ["Theo `team`: `requests` = mọi lần gọi, thành công hay không.", "`success_rate` = số lần thành công / mọi lần gọi × 100 (2 chữ số).",
     "`cost` = (input token × `input_price` + output token × `output_price`) / 1.000.000 trên **mọi** lần gọi (2 chữ số)."],
    [("team", "team", "team"), ("requests", "all calls", "mọi lần gọi"), ("success_rate", "% successful", "% thành công"), ("cost", "cost in VND", "chi phí (VND)")],
    """
    SELECT r.team, COUNT(*) AS requests,
           ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
           ROUND(SUM(r.input_tokens::numeric * p.input_price + r.output_tokens::numeric * p.output_price) / 1000000, 2) AS cost
    FROM ai_requests r
    CROSS JOIN token_prices p
    GROUP BY r.team
    ORDER BY cost DESC, r.team;
    """,
    """
    SELECT r.team, COUNT(*) AS requests,
           ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
           ROUND(SUM((r.input_tokens + r.output_tokens)::numeric * p.input_price) / 1000000, 2) AS cost
    FROM ai_requests r
    CROSS JOIN token_prices p
    GROUP BY r.team
    ORDER BY cost DESC, r.team;
    """,
    "charges output tokens at the input price", "tính output token theo giá của input token",
    ["Compare the cost formula in the draft with the price list: two prices exist, the draft uses one.", "Price each kind of token separately, then sum.",
     "Keep failed calls: the provider charges them."],
    ["So công thức chi phí trong bản nháp với bảng giá: có hai mức giá nhưng bản nháp chỉ dùng một.", "Nhân từng loại token với đúng giá của nó rồi mới cộng.",
     "Giữ lại các lần gọi lỗi vì nhà cung cấp vẫn tính tiền."],
    "Which team would you talk to first: the one with the highest cost or the one with the lowest success rate? What would you ask?",
    "Bạn sẽ trao đổi với team nào trước: team tốn nhiều nhất hay team có success rate thấp nhất? Bạn sẽ hỏi gì?",
    ["tokens", "cost"], "By `cost` descending, then `team` A→Z.", "Theo `cost` giảm dần, rồi `team` A→Z.",
    [("success_only", "ignores the cost of failed calls", "bỏ qua chi phí của các lần gọi lỗi", """
    SELECT r.team, COUNT(*) AS requests,
           ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
           ROUND(SUM(CASE WHEN r.status = 'success' THEN r.input_tokens::numeric * p.input_price + r.output_tokens::numeric * p.output_price ELSE 0 END) / 1000000, 2) AS cost
    FROM ai_requests r CROSS JOIN token_prices p GROUP BY r.team ORDER BY cost DESC, r.team;
    """)])


# ------------------------------------------------------------------ 2. Prompt engineering
def _prompt_runs(rng, t):
    rows, n = [], 0
    for case in range(1, ri(rng, 9, 14)):
        for v, base in (("v1-basic", 0.45), ("v2-context", 0.65), ("v3-examples", 0.8)):
            for run in range(1, ri(rng, 1, 3) + 1):
                n += 1
                rows.append((n, case, v, run, bool(rng.random() < base), ri(rng, 200, 2500)))
    return {"prompt_runs": rows}


P802 = A(
    "802", "prompt-version-test", "Which Prompt Version Wins?", "Phiên bản prompt nào tốt nhất?", "medium",
    "Kite Commerce tests three versions of a text-to-SQL prompt on the same business questions. A question can be run several times "
    "with the same version. The team agreed to score only the **last run** of each question, so that no version benefits from extra tries.",
    "Kite Commerce so sánh ba phiên bản của một prompt text-to-SQL trên cùng bộ câu hỏi nghiệp vụ. Một câu hỏi có thể được chạy nhiều lần "
    "với cùng phiên bản. Cả team thống nhất chỉ chấm **lần chạy cuối** của mỗi câu, để không phiên bản nào được lợi nhờ thử nhiều lần.",
    {"prompt_runs": [("run_id", "INTEGER", "one execution", "một lần chạy"), ("case_id", "INTEGER", "business question", "câu hỏi nghiệp vụ"),
                     ("prompt_version", "TEXT", "prompt version", "phiên bản prompt"), ("run_no", "INTEGER", "1, 2, 3… within the question and version", "1, 2, 3… trong cùng câu hỏi và phiên bản"),
                     ("is_correct", "BOOLEAN", "result equals the verified answer", "kết quả khớp đáp án đã kiểm chứng"), ("total_tokens", "INTEGER", "tokens used", "số token đã dùng")]},
    _prompt_runs,
    ["For each question and version keep only the run with the highest `run_no`.", "Per `prompt_version`: `cases`, `correct`, `accuracy` = correct / cases × 100 (2 decimals).",
     "`avg_tokens` = average tokens of the kept runs (2 decimals)."],
    ["Với mỗi câu hỏi và phiên bản, chỉ giữ lần chạy có `run_no` lớn nhất.", "Theo `prompt_version`: `cases`, `correct`, `accuracy` = correct / cases × 100 (2 chữ số).",
     "`avg_tokens` = số token trung bình của các lần chạy được giữ lại (2 chữ số)."],
    [("prompt_version", "prompt version", "phiên bản prompt"), ("cases", "questions scored", "số câu được chấm"), ("correct", "correct questions", "số câu đúng"),
     ("accuracy", "% correct", "% đúng"), ("avg_tokens", "average tokens", "token trung bình")],
    """
    WITH ranked AS (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC) AS rn
        FROM prompt_runs
    )
    SELECT prompt_version, COUNT(*) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
           ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
           ROUND(AVG(total_tokens), 2) AS avg_tokens
    FROM ranked
    WHERE rn = 1
    GROUP BY prompt_version
    ORDER BY accuracy DESC, prompt_version;
    """,
    """
    SELECT prompt_version, COUNT(DISTINCT case_id) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
           ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy,
           ROUND(AVG(total_tokens), 2) AS avg_tokens
    FROM prompt_runs
    GROUP BY prompt_version
    ORDER BY accuracy DESC, prompt_version;
    """,
    "scores every run instead of the last run of each question", "chấm mọi lần chạy thay vì lần chạy cuối của mỗi câu",
    ["State the grain first: the score needs one row per question and version.", "ROW_NUMBER with run_no descending marks the last run.", "Aggregate only the rows with rn = 1."],
    ["Xác định grain trước: điểm số cần một dòng cho mỗi câu hỏi và phiên bản.", "ROW_NUMBER sắp theo run_no giảm dần để đánh dấu lần chạy cuối.", "Chỉ tổng hợp các dòng có rn = 1."],
    "The best version may also use the most tokens. How would you decide whether the extra accuracy is worth its cost?",
    "Phiên bản chính xác nhất có thể cũng tốn token nhất. Bạn dựa vào đâu để quyết định mức tăng chính xác đó có đáng tiền không?",
    ["prompt-engineering", "window-function"], "By `accuracy` descending, then `prompt_version` A→Z.", "Theo `accuracy` giảm dần, rồi `prompt_version` A→Z.",
    [("first_run", "keeps the first run instead of the last", "giữ lần chạy đầu thay vì lần cuối", """
    WITH ranked AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no) AS rn FROM prompt_runs)
    SELECT prompt_version, COUNT(*) AS cases, COUNT(*) FILTER (WHERE is_correct) AS correct,
           ROUND(COUNT(*) FILTER (WHERE is_correct) * 100.0 / COUNT(*), 2) AS accuracy, ROUND(AVG(total_tokens), 2) AS avg_tokens
    FROM ranked WHERE rn = 1 GROUP BY prompt_version ORDER BY accuracy DESC, prompt_version;
    """)])


# ------------------------------------------------------------------ 3. AI-assisted SQL
def _fanout(rng, t):
    orders, items, pays, it, pa = [], [], [], 0, 0
    for o in range(1, ri(rng, 14, 22)):
        orders.append((o, pick(rng, ["App", "Website", "Marketplace"])))
        total = 0
        for _ in range(ri(rng, 1, 3)):
            it += 1
            q, pr = ri(rng, 1, 3), ri(rng, 5, 60) * 10000
            total += q * pr
            items.append((it, o, q, pr))
        parts = 2 if rng.random() < 0.4 else 1
        for k in range(parts):
            pa += 1
            pays.append((pa, o, total // parts))
    return {"orders": orders, "order_items": items, "payments": pays}


P803 = A(
    "803", "fan-out-join", "Revenue Doubled Overnight", "Doanh thu tăng gấp đôi sau một đêm", "medium",
    "The assistant at Kite Commerce was asked for the ordered value and the paid amount per channel. The dashboard now shows far more "
    "revenue than the accounting system. An order can have several items **and** several payments.",
    "Trợ lý AI tại Kite Commerce được yêu cầu tính giá trị đặt hàng và số tiền đã thanh toán theo kênh. Dashboard đang hiện doanh thu cao "
    "hơn hẳn hệ thống kế toán. Một đơn có thể có nhiều item **và** nhiều lần thanh toán.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("channel", "TEXT", "sales channel", "kênh bán")],
     "order_items": [("item_id", "INTEGER", "order line", "dòng hàng"), ("order_id", "INTEGER", "order", "đơn hàng"), ("quantity", "INTEGER", "units", "số lượng"), ("unit_price", "INTEGER", "price per unit (VND)", "đơn giá (VND)")],
     "payments": [("payment_id", "INTEGER", "payment", "lần thanh toán"), ("order_id", "INTEGER", "order", "đơn hàng"), ("amount", "INTEGER", "paid amount (VND)", "số tiền (VND)")]},
    _fanout,
    ["Per `channel`: `orders` = number of orders.", "`ordered_value` = sum of `quantity × unit_price`, each item counted once.", "`paid_amount` = sum of `amount`, each payment counted once."],
    ["Theo `channel`: `orders` = số đơn hàng.", "`ordered_value` = tổng `quantity × unit_price`, mỗi item chỉ tính một lần.", "`paid_amount` = tổng `amount`, mỗi lần thanh toán chỉ tính một lần."],
    [("channel", "sales channel", "kênh bán"), ("orders", "number of orders", "số đơn"), ("ordered_value", "value of the items", "giá trị các item"), ("paid_amount", "amount paid", "số tiền đã thanh toán")],
    """
    WITH i AS (
        SELECT order_id, SUM(quantity * unit_price) AS ordered_value
        FROM order_items
        GROUP BY order_id
    ),
    p AS (
        SELECT order_id, SUM(amount) AS paid_amount
        FROM payments
        GROUP BY order_id
    )
    SELECT o.channel, COUNT(*) AS orders, SUM(i.ordered_value) AS ordered_value, SUM(p.paid_amount) AS paid_amount
    FROM orders o
    LEFT JOIN i ON i.order_id = o.order_id
    LEFT JOIN p ON p.order_id = o.order_id
    GROUP BY o.channel
    ORDER BY ordered_value DESC, o.channel;
    """,
    """
    SELECT o.channel, COUNT(DISTINCT o.order_id) AS orders,
           SUM(i.quantity * i.unit_price) AS ordered_value,
           SUM(p.amount) AS paid_amount
    FROM orders o
    LEFT JOIN order_items i ON i.order_id = o.order_id
    LEFT JOIN payments p ON p.order_id = o.order_id
    GROUP BY o.channel
    ORDER BY ordered_value DESC, o.channel;
    """,
    "joins items and payments directly, so each multiplies the other (fan-out)", "join trực tiếp items với payments nên hai bảng nhân dòng lẫn nhau (fan-out)",
    ["Check the grain after each join: two items × two payments = four rows for one order.", "Aggregate items and payments to one row per order first.", "Join the two summaries to orders, then group by channel."],
    ["Kiểm tra grain sau mỗi lần join: hai item × hai lần thanh toán = bốn dòng cho một đơn.", "Tổng hợp items và payments về một dòng mỗi đơn trước.", "Join hai bảng tổng hợp vào orders rồi mới group theo kênh."],
    "`COUNT(DISTINCT order_id)` made the order count look right in the draft. Why does that make the error harder to notice?",
    "`COUNT(DISTINCT order_id)` khiến số đơn trong bản nháp trông vẫn đúng. Vì sao điều đó làm lỗi khó bị phát hiện hơn?",
    ["join", "fan-out"], "By `ordered_value` descending, then `channel` A→Z.", "Theo `ordered_value` giảm dần, rồi `channel` A→Z.",
    [("sum_distinct", "hides the fan-out with SUM(DISTINCT), which drops equal amounts", "che fan-out bằng SUM(DISTINCT) nên làm mất các số tiền trùng nhau", """
    SELECT o.channel, COUNT(DISTINCT o.order_id) AS orders, SUM(DISTINCT i.quantity * i.unit_price) AS ordered_value, SUM(DISTINCT p.amount) AS paid_amount
    FROM orders o LEFT JOIN order_items i ON i.order_id = o.order_id LEFT JOIN payments p ON p.order_id = o.order_id
    GROUP BY o.channel ORDER BY ordered_value DESC, o.channel;
    """)])


def _stores(rng, t):
    stores = [(i, f"Store {i:02d}", pick(rng, ["North", "Central", "South"])) for i in range(1, ri(rng, 8, 12))]
    orders, n = [], 0
    silent = {1 + int(x) for x in rng.choice(len(stores), 2, replace=False)}
    cancelled = pick(rng, [s[0] for s in stores if s[0] not in silent])
    for s in stores:
        if s[0] in silent:
            continue
        for _ in range(ri(rng, 2, 6)):
            n += 1
            st = "cancelled" if s[0] == cancelled or rng.random() < 0.25 else "completed"
            orders.append((n, s[0], ri(rng, 10, 90) * 10000, st))
    return {"stores": stores, "orders": orders}


P804 = A(
    "804", "missing-stores", "Three Stores Disappeared", "Ba cửa hàng biến mất khỏi báo cáo", "easy",
    "The operations director of Kite Commerce wants every store in the monthly report, **including stores without a completed order**. "
    "The draft uses a LEFT JOIN, yet some stores are missing.",
    "Giám đốc vận hành của Kite Commerce muốn báo cáo tháng có đủ mọi cửa hàng, **kể cả cửa hàng không có đơn hoàn tất**. "
    "Bản nháp có dùng LEFT JOIN nhưng vẫn thiếu vài cửa hàng.",
    {"stores": [("store_id", "INTEGER", "store", "cửa hàng"), ("store_name", "TEXT", "name", "tên"), ("region", "TEXT", "region", "vùng")],
     "orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("store_id", "INTEGER", "store", "cửa hàng"), ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)"), ("status", "TEXT", "'completed' or 'cancelled'", "'completed' hoặc 'cancelled'")]},
    _stores,
    ["One row per store, for every store in `stores`.", "`completed_orders` = number of completed orders, 0 if none.", "`revenue` = sum of `amount` of completed orders, 0 if none (not NULL)."],
    ["Mỗi cửa hàng trong `stores` là một dòng, không thiếu cửa hàng nào.", "`completed_orders` = số đơn hoàn tất, không có thì là 0.", "`revenue` = tổng `amount` của đơn hoàn tất, không có thì là 0 (không phải NULL)."],
    [("store_name", "store", "cửa hàng"), ("region", "region", "vùng"), ("completed_orders", "completed orders", "số đơn hoàn tất"), ("revenue", "completed revenue", "doanh thu hoàn tất")],
    """
    SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
    FROM stores s
    LEFT JOIN orders o ON o.store_id = s.store_id AND o.status = 'completed'
    GROUP BY s.store_id, s.store_name, s.region
    ORDER BY revenue DESC, s.store_name;
    """,
    """
    SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
    FROM stores s
    LEFT JOIN orders o ON o.store_id = s.store_id
    WHERE o.status = 'completed'
    GROUP BY s.store_id, s.store_name, s.region
    ORDER BY revenue DESC, s.store_name;
    """,
    "filters the right table in WHERE, which turns the LEFT JOIN into an INNER JOIN", "lọc bảng bên phải trong WHERE nên LEFT JOIN trở thành INNER JOIN",
    ["Compare the number of rows with the number of stores: that single check exposes the error.", "For a store without orders `o.status` is NULL, and WHERE removes the row.", "Move the condition into the ON clause."],
    ["So số dòng kết quả với số cửa hàng: chỉ một phép kiểm tra này là lộ lỗi.", "Cửa hàng không có đơn thì `o.status` là NULL, và WHERE loại luôn dòng đó.", "Chuyển điều kiện vào mệnh đề ON."],
    "Which business decision could go wrong if the stores without sales were silently missing from the report?",
    "Quyết định kinh doanh nào có thể sai nếu các cửa hàng không có doanh số âm thầm biến mất khỏi báo cáo?",
    ["left-join", "completeness"], "By `revenue` descending, then `store_name` A→Z.", "Theo `revenue` giảm dần, rồi `store_name` A→Z.",
    [("count_star", "COUNT(*) gives 1 for a store without orders", "COUNT(*) trả về 1 cho cửa hàng không có đơn", """
    SELECT s.store_name, s.region, COUNT(*) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
    FROM stores s LEFT JOIN orders o ON o.store_id = s.store_id AND o.status = 'completed'
    GROUP BY s.store_id, s.store_name, s.region ORDER BY revenue DESC, s.store_name;
    """)])


def _period(rng, t):
    m = pick(rng, [3, 5, 7, 8, 10])
    start, end = date(2026, m, 1), date(2026, m, 31)
    rows = []
    for i in range(1, ri(rng, 24, 36)):
        d = datetime(2026, m, 1) + timedelta(minutes=ri(rng, -4 * 1440, 35 * 1440))
        rows.append((i, str(d), pick(rng, ["Card", "E-wallet", "Cash"]), ri(rng, 5, 80) * 10000))
    n = len(rows)
    rows += [(n + 1, f"{end} 21:35:00", "Card", 910000), (n + 2, f"{end} 09:10:00", "E-wallet", 640000),
             (n + 3, f"{end + timedelta(days=1)} 00:00:00", "Card", 770000), (n + 4, f"{start} 00:00:00", "Cash", 330000)]
    return {"payments": rows, "report_period": [(str(start), str(end))]}


P805 = A(
    "805", "last-day-of-month", "The Last Day Is Missing", "Thiếu mất ngày cuối tháng", "medium",
    "Finance closes the month at Kite Commerce with a payment report. The total from the draft is lower than the bank statement every month, "
    "and the gap is always about one day of sales.",
    "Finance chốt tháng tại Kite Commerce bằng một báo cáo thanh toán. Tháng nào số tổng từ bản nháp cũng thấp hơn sao kê ngân hàng, và "
    "khoảng lệch luôn xấp xỉ doanh số một ngày.",
    {"payments": [("payment_id", "INTEGER", "payment", "lần thanh toán"), ("paid_at", "TIMESTAMP", "date and time of payment", "ngày giờ thanh toán"),
                  ("method", "TEXT", "payment method", "phương thức"), ("amount", "INTEGER", "amount (VND)", "số tiền (VND)")],
     "report_period": [("start_date", "DATE", "first day of the period (one row)", "ngày đầu kỳ (bảng một dòng)"), ("end_date", "DATE", "last day of the period, included", "ngày cuối kỳ, tính cả ngày này")]},
    _period,
    ["Include every payment from the start of `start_date` to the end of `end_date`, at any time of day.", "A payment at 00:00:00 on the day after `end_date` is **not** in the period.",
     "Per `method`: `payments`, `amount` (total) and `share` = % of the total amount (2 decimals)."],
    ["Lấy mọi thanh toán từ đầu ngày `start_date` đến hết ngày `end_date`, bất kể giờ nào.", "Thanh toán lúc 00:00:00 của ngày liền sau `end_date` **không** thuộc kỳ.",
     "Theo `method`: `payments`, `amount` (tổng tiền) và `share` = % trên tổng tiền (2 chữ số)."],
    [("method", "payment method", "phương thức"), ("payments", "number of payments", "số lần thanh toán"), ("amount", "total amount", "tổng tiền"), ("share", "% of the total", "% tổng tiền")],
    """
    SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
           ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
    FROM payments p
    CROSS JOIN report_period r
    WHERE p.paid_at >= r.start_date
      AND p.paid_at < r.end_date + 1
    GROUP BY p.method
    ORDER BY amount DESC, p.method;
    """,
    """
    SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
           ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
    FROM payments p
    CROSS JOIN report_period r
    WHERE p.paid_at BETWEEN r.start_date AND r.end_date
    GROUP BY p.method
    ORDER BY amount DESC, p.method;
    """,
    "BETWEEN stops at 00:00:00 of the last day", "BETWEEN dừng ở 00:00:00 của ngày cuối kỳ",
    ["`end_date` compared with a timestamp means midnight at the start of that day.", "Use a half-open interval: >= start and < the day after the end.", "Test the two boundaries on purpose: 21:35 on the last day and 00:00 on the next."],
    ["Khi so với timestamp, `end_date` được hiểu là 00:00 đầu ngày hôm đó.", "Dùng khoảng nửa mở: >= ngày đầu và < ngày liền sau ngày cuối.", "Chủ động kiểm tra hai biên: 21:35 ngày cuối kỳ và 00:00 ngày hôm sau."],
    "What would you add to your prompt so that the assistant gets date boundaries right next time?",
    "Bạn sẽ bổ sung gì vào prompt để lần sau trợ lý xử lý đúng biên ngày tháng?",
    ["date-boundary", "timestamp"], "By `amount` descending, then `method` A→Z.", "Theo `amount` giảm dần, rồi `method` A→Z.",
    [("includes_next_midnight", "BETWEEN start AND end + 1 also takes midnight of the next day", "BETWEEN start AND end + 1 lấy luôn 00:00 của ngày hôm sau", """
    SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount, ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
    FROM payments p CROSS JOIN report_period r WHERE p.paid_at BETWEEN r.start_date AND r.end_date + 1
    GROUP BY p.method ORDER BY amount DESC, p.method;
    """)])


# ------------------------------------------------------------------ 4. Data cleaning
def _tickets(rng, t):
    variants = ["delivery", "Delivery", " delivery ", "DELIVERY", "late delivery", "refund", "Refund", "money back", "product quality", "Product Quality "]
    odd = ["angry customer", "other??", "shipping/refund"]
    rows = []
    for i in range(1, ri(rng, 26, 40)):
        x = rng.random()
        rows.append((i, None if x < 0.08 else pick(rng, odd) if x < 0.2 else pick(rng, variants)))
    n = len(rows)
    rows += [(n + 1, " delivery "), (n + 2, "Money Back"), (n + 3, None), (n + 4, "angry customer")]
    return {"tickets": rows, "label_map": [("delivery", "Delivery"), ("late delivery", "Delivery"), ("refund", "Refund"), ("money back", "Refund"), ("product quality", "Product quality")]}


P806 = A(
    "806", "ai-label-standardise", "Tame the AI Labels", "Chuẩn hóa nhãn do AI gán", "medium",
    "An AI model labels the support tickets of Kite Commerce. It was not given a fixed list, so the same topic comes back in many spellings. "
    "The team keeps a table of approved labels. Anything else must go to a person.",
    "Một mô hình AI gán nhãn cho ticket hỗ trợ của Kite Commerce. Mô hình không được cung cấp danh sách cố định nên cùng một chủ đề lại có "
    "nhiều cách viết. Team có một bảng nhãn đã duyệt, mọi nhãn khác phải chuyển cho người xem lại.",
    {"tickets": [("ticket_id", "INTEGER", "support ticket", "ticket hỗ trợ"), ("ai_label", "TEXT", "label written by the model, may be NULL", "nhãn do mô hình viết, có thể NULL")],
     "label_map": [("raw_label", "TEXT", "accepted spelling, lower case, no outer spaces", "cách viết được chấp nhận, chữ thường, không có khoảng trắng hai đầu"), ("clean_label", "TEXT", "approved label", "nhãn đã duyệt")]},
    _tickets,
    ["Compare labels ignoring case and outer spaces.", "`label` = `clean_label` from the map, or `'Needs review'` when the label is missing or not in the map.",
     "Per `label`: `tickets` and `share` = % of **all** tickets (2 decimals)."],
    ["So khớp nhãn không phân biệt chữ hoa, chữ thường và khoảng trắng hai đầu.", "`label` = `clean_label` trong bảng map, hoặc `'Needs review'` khi thiếu nhãn hay nhãn không có trong map.",
     "Theo `label`: `tickets` và `share` = % trên **mọi** ticket (2 chữ số)."],
    [("label", "approved label or 'Needs review'", "nhãn đã duyệt hoặc 'Needs review'"), ("tickets", "number of tickets", "số ticket"), ("share", "% of all tickets", "% mọi ticket")],
    """
    SELECT COALESCE(m.clean_label, 'Needs review') AS label, COUNT(*) AS tickets,
           ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
    FROM tickets t
    LEFT JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
    GROUP BY COALESCE(m.clean_label, 'Needs review')
    ORDER BY tickets DESC, label;
    """,
    """
    SELECT m.clean_label AS label, COUNT(*) AS tickets,
           ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
    FROM tickets t
    JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
    GROUP BY m.clean_label
    ORDER BY tickets DESC, label;
    """,
    "INNER JOIN drops every ticket whose label is not in the map", "INNER JOIN làm mất mọi ticket có nhãn không nằm trong bảng map",
    ["Reconcile: the sum of `tickets` must equal the number of rows in the source.", "LEFT JOIN keeps unmatched tickets and COALESCE sends them to review.", "The shares then use all tickets as the denominator."],
    ["Đối chiếu: tổng `tickets` phải bằng số dòng của bảng nguồn.", "LEFT JOIN giữ lại ticket không khớp và COALESCE đưa chúng vào nhóm cần xem lại.", "Khi đó tỷ trọng mới có mẫu số là mọi ticket."],
    "How would you change the labelling prompt so that fewer tickets need a review?",
    "Bạn sẽ sửa prompt gán nhãn như thế nào để giảm số ticket phải xem lại?",
    ["data-cleaning", "classification"], "By `tickets` descending, then `label` A→Z.", "Theo `tickets` giảm dần, rồi `label` A→Z.",
    [("no_normalise", "compares raw labels, so spaces and capitals do not match", "so khớp nhãn thô nên khoảng trắng và chữ hoa không khớp", """
    SELECT COALESCE(m.clean_label, 'Needs review') AS label, COUNT(*) AS tickets, ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
    FROM tickets t LEFT JOIN label_map m ON m.raw_label = t.ai_label GROUP BY COALESCE(m.clean_label, 'Needs review') ORDER BY tickets DESC, label;
    """)])


def _dups(rng, t):
    names = ["an", "binh", "chi", "dung", "giang", "hoa", "khanh", "linh", "minh", "nga", "phuc", "quan"]
    rows, n = [], 0
    for nm in names[: ri(rng, 8, 12)]:
        for _ in range(ri(rng, 1, 3)):
            n += 1
            mail = f"{nm}@example.com"
            mail = pick(rng, [mail, mail.upper(), f" {mail}", mail.capitalize()])
            rows.append((n, mail, pick(rng, ["Ha Noi", "Da Nang", "Hue", "Can Tho"]), str(date(2026, 1, 1) + timedelta(days=ri(rng, 0, 200)))))
    rows += [(n + 1, None, "Hue", "2026-03-02"), (n + 2, None, "Ha Noi", "2026-04-11"), (n + 3, "tie@example.com", "Hue", "2026-05-05"), (n + 4, "TIE@example.com", "Da Nang", "2026-05-05")]
    return {"customers_raw": rows}


P807 = A(
    "807", "safe-deduplication", "Deduplicate without Losing Customers", "Khử trùng lặp mà không mất khách", "hard",
    "Kite Commerce merges customer lists from two systems. The assistant proposed a deduplication query. The CRM manager noticed that the same "
    "person still appears several times, while customers without an e-mail shrank to a single row.",
    "Kite Commerce gộp danh sách khách hàng từ hai hệ thống. Trợ lý AI đề xuất một query khử trùng lặp. Quản lý CRM nhận thấy có người vẫn "
    "xuất hiện nhiều lần, trong khi các khách không có e-mail lại bị gộp còn một dòng.",
    {"customers_raw": [("record_id", "INTEGER", "source record", "bản ghi nguồn"), ("email", "TEXT", "e-mail as typed, may be NULL", "e-mail như lúc nhập, có thể NULL"),
                       ("city", "TEXT", "city", "thành phố"), ("updated_at", "DATE", "last update", "lần cập nhật cuối")]},
    _dups,
    ["`email_key` = e-mail in lower case without outer spaces.", "Per `email_key` keep the record with the latest `updated_at`. On a tie keep the highest `record_id`.",
     "Records without an e-mail cannot be compared: keep **all** of them, with `email_key` NULL."],
    ["`email_key` = e-mail viết thường, bỏ khoảng trắng hai đầu.", "Với mỗi `email_key`, giữ bản ghi có `updated_at` mới nhất. Nếu bằng nhau thì giữ `record_id` lớn nhất.",
     "Bản ghi không có e-mail thì không so sánh được: giữ lại **tất cả**, với `email_key` là NULL."],
    [("record_id", "kept record", "bản ghi được giữ"), ("email_key", "normalised e-mail", "e-mail đã chuẩn hóa"), ("city", "city", "thành phố"), ("updated_at", "last update", "lần cập nhật cuối")],
    """
    WITH k AS (
        SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at
        FROM customers_raw
    ),
    r AS (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY email_key ORDER BY updated_at DESC, record_id DESC) AS rn
        FROM k
    )
    SELECT record_id, email_key, city, updated_at
    FROM r
    WHERE rn = 1 OR email_key IS NULL
    ORDER BY record_id;
    """,
    """
    WITH r AS (
        SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at,
               ROW_NUMBER() OVER (PARTITION BY email ORDER BY updated_at DESC, record_id DESC) AS rn
        FROM customers_raw
    )
    SELECT record_id, email_key, city, updated_at
    FROM r
    WHERE rn = 1
    ORDER BY record_id;
    """,
    "partitions by the raw e-mail and merges all records without an e-mail", "chia nhóm theo e-mail thô và gộp mọi bản ghi không có e-mail thành một",
    ["Normalise the key in a first step, then partition by the clean key.", "PARTITION BY puts all NULLs in one group, so treat them apart.", "Make the ordering deterministic with record_id as the tie-breaker."],
    ["Chuẩn hóa khóa ở bước đầu rồi mới chia nhóm theo khóa sạch.", "PARTITION BY gom mọi NULL vào một nhóm nên phải xử lý riêng.", "Thêm record_id làm tiêu chí phụ để thứ tự luôn xác định."],
    "Which evidence would you show the CRM manager before the duplicates are really deleted?",
    "Bạn sẽ đưa bằng chứng nào cho quản lý CRM trước khi thật sự xóa các bản ghi trùng?",
    ["data-cleaning", "deduplication"], "By `record_id` ascending.", "Theo `record_id` tăng dần.",
    [("drops_null", "removes the customers without an e-mail", "xóa mất khách không có e-mail", """
    WITH k AS (SELECT record_id, LOWER(TRIM(email)) AS email_key, city, updated_at FROM customers_raw),
         r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY email_key ORDER BY updated_at DESC, record_id DESC) AS rn FROM k)
    SELECT record_id, email_key, city, updated_at FROM r WHERE rn = 1 AND email_key IS NOT NULL ORDER BY record_id;
    """)])


# ------------------------------------------------------------------ 5. EDA & insight
def _mix(rng, t):
    rows = []
    d0, m0 = ri(rng, 7000, 9000), ri(rng, 2000, 3500)
    d1, m1 = ri(rng, 3000, 4500), ri(rng, 8000, 11000)
    rd, rm = rng.uniform(0.055, 0.07), rng.uniform(0.018, 0.026)
    for per, d, m, up in (("before", d0, m0, 1.0), ("after", d1, m1, rng.uniform(1.03, 1.12))):
        for dev, s, r in (("Desktop", d, rd), ("Mobile", m, rm)):
            rows.append((per, dev, s, int(s * r * up)))
    return {"funnel": rows}


P808 = A(
    "808", "verify-ai-claim", "Verify the Claim: Conversion Fell", "Kiểm chứng nhận định: conversion giảm", "medium",
    "The assistant summarised a new checkout page at Kite Commerce: *“Conversion improved on every device, so the average conversion improved.”* "
    "The product lead sees the opposite in the overall figure.",
    "Trợ lý AI tóm tắt kết quả trang checkout mới của Kite Commerce: *“Conversion tăng trên mọi thiết bị, nên conversion trung bình cũng tăng.”* "
    "Trưởng nhóm sản phẩm lại thấy con số tổng đi theo hướng ngược lại.",
    {"funnel": [("period", "TEXT", "'before' or 'after' the new page", "'before' hoặc 'after' khi đổi trang"), ("device", "TEXT", "device", "thiết bị"),
                ("sessions", "INTEGER", "sessions", "số session"), ("orders", "INTEGER", "orders", "số đơn")]},
    _mix,
    ["One row per `device` plus one row `Total`.", "`cr_before`, `cr_after` = orders / sessions × 100 (2 decimals). For `Total`, use the sum of orders over the sum of sessions.",
     "`change_pp` = after − before in percentage points, computed on unrounded rates, then rounded to 2 decimals."],
    ["Mỗi `device` một dòng, cộng thêm một dòng `Total`.", "`cr_before`, `cr_after` = orders / sessions × 100 (2 chữ số). Với `Total`, lấy tổng orders chia tổng sessions.",
     "`change_pp` = sau − trước theo điểm phần trăm, tính trên tỷ lệ chưa làm tròn rồi mới làm tròn 2 chữ số."],
    [("device", "device or 'Total'", "thiết bị hoặc 'Total'"), ("cr_before", "conversion before (%)", "conversion trước (%)"), ("cr_after", "conversion after (%)", "conversion sau (%)"), ("change_pp", "change in points", "thay đổi (điểm %)")],
    """
    WITH s AS (
        SELECT device, period, SUM(sessions) AS sessions, SUM(orders) AS orders FROM funnel GROUP BY device, period
        UNION ALL
        SELECT 'Total', period, SUM(sessions), SUM(orders) FROM funnel GROUP BY period
    ),
    r AS (
        SELECT device,
               MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b,
               MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a
        FROM s
        GROUP BY device
    )
    SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(a - b, 2) AS change_pp
    FROM r
    ORDER BY (device = 'Total'), device;
    """,
    """
    WITH r AS (
        SELECT device,
               MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b,
               MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a
        FROM funnel
        GROUP BY device
    ),
    t AS (
        SELECT device, b, a FROM r
        UNION ALL
        SELECT 'Total', AVG(b), AVG(a) FROM r
    )
    SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(a - b, 2) AS change_pp
    FROM t
    ORDER BY (device = 'Total'), device;
    """,
    "averages the two device rates for the Total row", "lấy trung bình hai tỷ lệ theo thiết bị để làm dòng Total",
    ["A ratio must be recomputed from its parts, never averaged.", "UNION ALL adds the Total from summed sessions and orders.", "Traffic moved to mobile, which converts less: a mix effect (Simpson's paradox)."],
    ["Tỷ lệ phải tính lại từ thành phần, không được lấy trung bình.", "UNION ALL thêm dòng Total từ tổng sessions và tổng orders.", "Traffic dịch sang mobile là nơi conversion thấp hơn: đây là mix effect (nghịch lý Simpson)."],
    "Rewrite the assistant's sentence so that it is true and useful for the product lead.",
    "Viết lại câu của trợ lý AI sao cho vừa đúng vừa hữu ích với trưởng nhóm sản phẩm.",
    ["simpsons-paradox", "eda"], "Devices A→Z, then `Total` last.", "Thiết bị theo A→Z, `Total` ở cuối.",
    [("swapped_change", "swaps before and after in the change", "đảo trước và sau khi tính thay đổi", """
    WITH s AS (SELECT device, period, sessions, orders FROM funnel UNION ALL SELECT 'Total', period, SUM(sessions), SUM(orders) FROM funnel GROUP BY period),
         r AS (SELECT device, MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b, MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a FROM s GROUP BY device)
    SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(b - a, 2) AS change_pp FROM r ORDER BY (device = 'Total'), device;
    """)])


def _drivers(rng, t):
    cats = ["Audio", "Beauty", "Fashion", "Home", "Sports", "Toys"]
    gone, new = pick(rng, ["Toys", "Sports"]), pick(rng, ["Audio", "Home"])
    rows = []
    for c in cats:
        base = ri(rng, 80, 400)
        if c != new:
            rows.append(("2026-Q1", c, base * 1000000))
        if c != gone:
            rows.append(("2026-Q2", c, int(base * rng.uniform(0.7, 1.15)) * 1000000))
    return {"category_revenue": rows}


P809 = A(
    "809", "change-drivers", "What Drives the Change?", "Điều gì tạo ra biến động?", "medium",
    "The assistant explained the revenue change between two quarters at Kite Commerce by category. Its contributions do not add up to the total change: "
    "one category was discontinued and another one was launched.",
    "Trợ lý AI giải thích biến động doanh thu giữa hai quý của Kite Commerce theo category. Các mức đóng góp cộng lại không bằng tổng biến động: "
    "có một category đã ngừng bán và một category mới ra mắt.",
    {"category_revenue": [("quarter", "TEXT", "two quarters, e.g. '2026-Q1'", "hai quý, ví dụ '2026-Q1'"), ("category", "TEXT", "category", "category"), ("revenue", "BIGINT", "revenue (VND). No row = no sales", "doanh thu (VND). Không có dòng = không bán")]},
    _drivers,
    ["Compare the later quarter with the earlier one, for **every** category sold in either quarter. A missing quarter counts as 0.", "`change` = later revenue − earlier revenue.",
     "`contribution_pp` = change / total revenue of the **earlier** quarter × 100 (2 decimals)."],
    ["So quý sau với quý trước cho **mọi** category có bán ở ít nhất một quý. Quý không có dữ liệu tính là 0.", "`change` = doanh thu quý sau − doanh thu quý trước.",
     "`contribution_pp` = change / tổng doanh thu **quý trước** × 100 (2 chữ số)."],
    [("category", "category", "category"), ("revenue_before", "earlier quarter", "quý trước"), ("revenue_after", "later quarter", "quý sau"), ("change", "change (VND)", "biến động (VND)"), ("contribution_pp", "points of total growth", "điểm % đóng góp vào tăng trưởng")],
    """
    WITH q AS (
        SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue
    ),
    c AS (
        SELECT r.category,
               COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q0), 0) AS revenue_before,
               COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q1), 0) AS revenue_after
        FROM category_revenue r
        CROSS JOIN q
        GROUP BY r.category
    )
    SELECT category, revenue_before, revenue_after, revenue_after - revenue_before AS change,
           ROUND((revenue_after - revenue_before) * 100.0 / SUM(revenue_before) OVER (), 2) AS contribution_pp
    FROM c
    ORDER BY change, category;
    """,
    """
    WITH q AS (
        SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue
    )
    SELECT a.category, a.revenue AS revenue_before, b.revenue AS revenue_after, b.revenue - a.revenue AS change,
           ROUND((b.revenue - a.revenue) * 100.0 / SUM(a.revenue) OVER (), 2) AS contribution_pp
    FROM category_revenue a
    CROSS JOIN q
    JOIN category_revenue b ON b.category = a.category AND b.quarter = q.q1
    WHERE a.quarter = q.q0
    ORDER BY change, a.category;
    """,
    "INNER JOIN between the quarters loses new and discontinued categories", "INNER JOIN giữa hai quý làm mất category mới và category đã ngừng bán",
    ["Check: the sum of `change` must equal the total change.", "Pivot with FILTER so that a category is kept when it has only one quarter.", "Divide each change by the same denominator so the contributions add up to total growth."],
    ["Kiểm tra: tổng `change` phải bằng tổng biến động.", "Xoay dữ liệu bằng FILTER để giữ cả category chỉ có một quý.", "Chia mọi mức thay đổi cho cùng một mẫu số để các đóng góp cộng lại bằng tăng trưởng chung."],
    "Name the largest negative driver. Is it a cause, or only the place where the change happened?",
    "Chỉ ra yếu tố kéo giảm mạnh nhất. Đó là nguyên nhân, hay mới chỉ là nơi biến động xảy ra?",
    ["driver-analysis", "eda"], "By `change` ascending, then `category` A→Z.", "Theo `change` tăng dần, rồi `category` A→Z.",
    [("own_growth", "divides by the category's own revenue", "chia cho doanh thu của chính category đó", """
    WITH q AS (SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue),
         c AS (SELECT r.category, COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q0), 0) AS revenue_before, COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q1), 0) AS revenue_after
               FROM category_revenue r CROSS JOIN q GROUP BY r.category)
    SELECT category, revenue_before, revenue_after, revenue_after - revenue_before AS change,
           ROUND((revenue_after - revenue_before) * 100.0 / NULLIF(revenue_before, 0), 2) AS contribution_pp FROM c ORDER BY change, category;
    """)])


# ------------------------------------------------------------------ 6. Validation & evaluation
def _labels(rng, t):
    labs = ["Delivery", "Quality", "Refund"]
    rows = []
    for i in range(1, ri(rng, 34, 50)):
        h = pick(rng, labs + ["Delivery"])
        a = h if rng.random() < 0.7 else pick(rng, labs)
        rows.append((i, h, a))
    n = len(rows)
    rows += [(n + 1, "Fraud", "Refund"), (n + 2, "Fraud", "Quality"), (n + 3, "Delivery", "Refund")]  # Fraud is never predicted
    return {"golden_set": rows}


P810 = A(
    "810", "precision-recall", "Precision and Recall of an AI Classifier", "Precision và recall của bộ phân loại AI", "hard",
    "Kite Commerce wants to route tickets automatically with an AI classifier. Two agents labelled a golden set by hand. The assistant's evaluation reports one "
    "figure per label and does not mention that a rare label is never predicted.",
    "Kite Commerce muốn tự động chuyển ticket bằng một bộ phân loại AI. Hai nhân viên đã gán nhãn thủ công một golden set. Bản đánh giá của trợ lý AI "
    "chỉ có các nhãn mà mô hình từng dự đoán, nên không cho thấy có một nhãn hiếm chưa bao giờ được dự đoán.",
    {"golden_set": [("ticket_id", "INTEGER", "ticket", "ticket"), ("human_label", "TEXT", "verified label", "nhãn đã kiểm chứng"), ("ai_label", "TEXT", "label predicted by the model", "nhãn mô hình dự đoán")]},
    _labels,
    ["One row per label that appears in `human_label` **or** `ai_label`.", "`tp` = both say the label, `fp` = only the model says it, `fn` = only the human says it.",
     "`precision` = tp / (tp + fp) × 100, `recall` = tp / (tp + fn) × 100 (2 decimals). NULL when the denominator is 0."],
    ["Mỗi nhãn xuất hiện trong `human_label` **hoặc** `ai_label` là một dòng.", "`tp` = cả hai cùng chọn nhãn, `fp` = chỉ mô hình chọn, `fn` = chỉ con người chọn.",
     "`precision` = tp / (tp + fp) × 100, `recall` = tp / (tp + fn) × 100 (2 chữ số). NULL khi mẫu số bằng 0."],
    [("label", "label", "nhãn"), ("tp", "true positives", "true positive"), ("fp", "false positives", "false positive"), ("fn", "false negatives", "false negative"), ("precision", "precision (%)", "precision (%)"), ("recall", "recall (%)", "recall (%)")],
    """
    WITH l AS (
        SELECT human_label AS label FROM golden_set
        UNION
        SELECT ai_label FROM golden_set
    ),
    c AS (
        SELECT l.label,
               COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp,
               COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
               COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn
        FROM l
        CROSS JOIN golden_set g
        GROUP BY l.label
    )
    SELECT label, tp, fp, fn,
           ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS precision,
           ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS recall
    FROM c
    ORDER BY label;
    """,
    """
    WITH c AS (
        SELECT l.label,
               COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp,
               COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
               COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn
        FROM (SELECT DISTINCT ai_label AS label FROM golden_set) l
        CROSS JOIN golden_set g
        GROUP BY l.label
    )
    SELECT label, tp, fp, fn,
           ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS precision,
           ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS recall
    FROM c
    ORDER BY label;
    """,
    "lists only predicted labels, so the label the model always misses is hidden", "chỉ liệt kê nhãn được dự đoán nên giấu mất nhãn mà mô hình luôn bỏ sót",
    ["Build the list of labels from both columns with UNION.", "Compare every label with every ticket and count the three cases with FILTER.", "NULLIF avoids a division by zero for a label that is never predicted."],
    ["Lập danh sách nhãn từ cả hai cột bằng UNION.", "So từng nhãn với từng ticket và đếm ba trường hợp bằng FILTER.", "NULLIF tránh chia cho 0 với nhãn không bao giờ được dự đoán."],
    "For a label such as Fraud, would you rather have high precision or high recall? Explain the cost of each error.",
    "Với một nhãn như Fraud, bạn ưu tiên precision hay recall? Hãy giải thích cái giá của từng loại sai.",
    ["evaluation", "precision-recall"], "By `label` A→Z.", "Theo `label` A→Z.",
    [("swapped", "swaps precision and recall", "đảo precision và recall", """
    WITH l AS (SELECT human_label AS label FROM golden_set UNION SELECT ai_label FROM golden_set),
         c AS (SELECT l.label, COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label = l.label) AS tp, COUNT(*) FILTER (WHERE g.human_label <> l.label AND g.ai_label = l.label) AS fp,
                      COUNT(*) FILTER (WHERE g.human_label = l.label AND g.ai_label <> l.label) AS fn FROM l CROSS JOIN golden_set g GROUP BY l.label)
    SELECT label, tp, fp, fn, ROUND(tp * 100.0 / NULLIF(tp + fn, 0), 2) AS precision, ROUND(tp * 100.0 / NULLIF(tp + fp, 0), 2) AS recall FROM c ORDER BY label;
    """)])


def _recon(rng, t):
    chans = ["App", "Kiosk", "Marketplace", "Partner", "Website"]
    miss, ghost, bad = "Kiosk", "Partner", pick(rng, ["App", "Website"])
    orders, n, report = [], 0, []
    for c in chans:
        tot = 0
        if c != ghost:
            for _ in range(ri(rng, 3, 7)):
                n += 1
                a = ri(rng, 20, 200) * 10000
                ok = rng.random() > 0.2
                tot += a if ok else 0
                orders.append((n, c, a, "completed" if ok else "cancelled"))
            n += 1
            orders.append((n, c, 1500000, "completed"))
            tot += 1500000
        if c != miss:
            report.append((c, 2500000 if c == ghost else int(tot * rng.uniform(1.05, 1.3)) if c == bad else int(tot * 1.005)))
    return {"orders": orders, "ai_report": report}


P811 = A(
    "811", "reconcile-ai-report", "Reconcile the AI Report", "Đối chiếu báo cáo do AI tạo", "hard",
    "An assistant wrote the monthly revenue table of Kite Commerce. Before it goes to the board, you reconcile it with the order system. "
    "A channel can be missing from the report, or appear in the report without existing in the source.",
    "Trợ lý AI đã viết bảng doanh thu tháng của Kite Commerce. Trước khi gửi hội đồng quản trị, bạn đối chiếu với hệ thống đơn hàng. "
    "Có thể có kênh bị thiếu trong báo cáo, hoặc kênh có trong báo cáo nhưng không tồn tại ở nguồn.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("channel", "TEXT", "sales channel", "kênh bán"), ("amount", "BIGINT", "order value (VND)", "giá trị đơn (VND)"), ("status", "TEXT", "'completed' or 'cancelled'", "'completed' hoặc 'cancelled'")],
     "ai_report": [("channel", "TEXT", "channel in the report", "kênh trong báo cáo"), ("reported_revenue", "BIGINT", "revenue in the report (VND)", "doanh thu trong báo cáo (VND)")]},
    _recon,
    ["Source revenue = sum of `amount` of **completed** orders per channel.", "One row per channel found in the source **or** the report. Show NULL where a side has no value.",
     "`status` = 'missing in report' (no reported value), 'not in source' (no source value), 'match' when |reported − source| ≤ 1% of source, otherwise 'mismatch'."],
    ["Doanh thu nguồn = tổng `amount` của đơn **completed** theo kênh.", "Mỗi kênh có ở nguồn **hoặc** báo cáo là một dòng. Bên nào không có thì để NULL.",
     "`status` = 'missing in report' (báo cáo thiếu), 'not in source' (nguồn không có), 'match' khi |reported − source| ≤ 1% của source, còn lại là 'mismatch'."],
    [("channel", "channel", "kênh"), ("source_revenue", "revenue in the order system", "doanh thu ở hệ thống nguồn"), ("reported_revenue", "revenue in the report", "doanh thu trong báo cáo"), ("status", "result of the check", "kết quả đối chiếu")],
    """
    WITH s AS (
        SELECT channel, SUM(amount) AS source_revenue
        FROM orders
        WHERE status = 'completed'
        GROUP BY channel
    )
    SELECT COALESCE(s.channel, r.channel) AS channel, s.source_revenue, r.reported_revenue,
           CASE WHEN r.channel IS NULL THEN 'missing in report'
                WHEN s.channel IS NULL THEN 'not in source'
                WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match'
                ELSE 'mismatch' END AS status
    FROM s
    FULL JOIN ai_report r ON r.channel = s.channel
    ORDER BY channel;
    """,
    """
    WITH s AS (
        SELECT channel, SUM(amount) AS source_revenue
        FROM orders
        WHERE status = 'completed'
        GROUP BY channel
    )
    SELECT r.channel, s.source_revenue, r.reported_revenue,
           CASE WHEN s.channel IS NULL THEN 'not in source'
                WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match'
                ELSE 'mismatch' END AS status
    FROM ai_report r
    LEFT JOIN s ON s.channel = r.channel
    ORDER BY r.channel;
    """,
    "starts from the report, so a channel the report forgot is never checked", "xuất phát từ báo cáo nên không bao giờ phát hiện kênh bị báo cáo bỏ quên",
    ["A reconciliation must look in both directions: FULL JOIN keeps unmatched rows of each side.", "Test the missing sides first in the CASE.", "Then compare the difference with the tolerance."],
    ["Đối chiếu phải nhìn từ cả hai phía: FULL JOIN giữ lại dòng không khớp của mỗi bên.", "Trong CASE, xét trường hợp thiếu một bên trước.", "Sau đó mới so chênh lệch với ngưỡng cho phép."],
    "Which status would you investigate first before the board meeting, and why?",
    "Trước buổi họp hội đồng quản trị, bạn sẽ điều tra trạng thái nào đầu tiên, vì sao?",
    ["reconciliation", "full-join"], "By `channel` A→Z.", "Theo `channel` A→Z.",
    [("all_orders", "includes cancelled orders in the source", "tính cả đơn đã hủy vào nguồn", """
    WITH s AS (SELECT channel, SUM(amount) AS source_revenue FROM orders GROUP BY channel)
    SELECT COALESCE(s.channel, r.channel) AS channel, s.source_revenue, r.reported_revenue,
           CASE WHEN r.channel IS NULL THEN 'missing in report' WHEN s.channel IS NULL THEN 'not in source'
                WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match' ELSE 'mismatch' END AS status
    FROM s FULL JOIN ai_report r ON r.channel = s.channel ORDER BY channel;
    """)])


# ------------------------------------------------------------------ 7. Privacy & governance
def _privacy(rng, t):
    rows, n, c = [], 0, 0
    for city, k in (("Ha Noi", ri(rng, 6, 9)), ("Da Nang", ri(rng, 4, 6)), ("Hue", 2), ("Can Tho", ri(rng, 1, 5))):
        for _ in range(k):
            c += 1
            for _ in range(ri(rng, 2, 4)):
                n += 1
                rows.append((n, c, city, ri(rng, 10, 150) * 10000))
    return {"purchases": rows, "privacy_rules": [(pick(rng, [4, 5]),)]}


P812 = A(
    "812", "small-group-suppression", "Share Data without Exposing People", "Chia sẻ dữ liệu mà không lộ danh tính", "medium",
    "Kite Commerce wants to paste a summary by city into an external AI tool. The privacy team applies a rule: the spending of a group with too few "
    "customers must be hidden, because someone could recognise a person behind the number.",
    "Kite Commerce muốn dán bảng tổng hợp theo thành phố vào một công cụ AI bên ngoài. Bộ phận bảo mật có quy định: nhóm có quá ít khách "
    "thì phải ẩn mức chi tiêu, vì người khác có thể đoán ra khách hàng đứng sau con số.",
    {"purchases": [("purchase_id", "INTEGER", "purchase", "lần mua"), ("customer_id", "INTEGER", "customer", "khách hàng"), ("city", "TEXT", "city", "thành phố"), ("amount", "INTEGER", "amount (VND)", "số tiền (VND)")],
     "privacy_rules": [("min_customers", "INTEGER", "smallest group that may be shown (one row)", "quy mô nhóm nhỏ nhất được hiển thị (bảng một dòng)")]},
    _privacy,
    ["Per `city`: `customers` = number of **different** customers.", "`avg_spend` = total amount / customers (2 decimals), but NULL when `customers` < `min_customers`.",
     "`is_suppressed` = true when `avg_spend` is hidden by the rule."],
    ["Theo `city`: `customers` = số khách hàng **khác nhau**.", "`avg_spend` = tổng tiền / số khách (2 chữ số), nhưng là NULL khi `customers` < `min_customers`.",
     "`is_suppressed` = true khi `avg_spend` bị ẩn theo quy định."],
    [("city", "city", "thành phố"), ("customers", "different customers", "số khách khác nhau"), ("avg_spend", "spend per customer or NULL", "chi tiêu mỗi khách hoặc NULL"), ("is_suppressed", "hidden by the rule", "bị ẩn theo quy định")],
    """
    SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
           CASE WHEN COUNT(DISTINCT p.customer_id) >= r.min_customers
                THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
           COUNT(DISTINCT p.customer_id) < r.min_customers AS is_suppressed
    FROM purchases p
    CROSS JOIN privacy_rules r
    GROUP BY p.city, r.min_customers
    ORDER BY p.city;
    """,
    """
    SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
           CASE WHEN COUNT(*) >= r.min_customers
                THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
           COUNT(*) < r.min_customers AS is_suppressed
    FROM purchases p
    CROSS JOIN privacy_rules r
    GROUP BY p.city, r.min_customers
    ORDER BY p.city;
    """,
    "applies the rule to the number of purchases, not customers", "áp quy định lên số lần mua thay vì số khách",
    ["The rule protects people, so count people: COUNT(DISTINCT customer_id).", "Bring the threshold in with a CROSS JOIN and group by it.", "Use one identical condition for the value and the flag."],
    ["Quy định bảo vệ con người nên phải đếm người: COUNT(DISTINCT customer_id).", "Lấy ngưỡng bằng CROSS JOIN và đưa nó vào GROUP BY.", "Dùng cùng một điều kiện cho giá trị và cờ đánh dấu."],
    "If you also publish the company total, could someone work out the hidden value? What would you do about it?",
    "Nếu công bố thêm số tổng toàn công ty, người khác có suy ra được giá trị đã ẩn không? Bạn xử lý thế nào?",
    ["privacy", "aggregation"], "By `city` A→Z.", "Theo `city` A→Z.",
    [("hides_too_much", "uses > instead of >=, hiding a group of exactly the minimum size, and removes small cities", "loại hẳn các thành phố nhỏ khỏi bảng", """
    SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers, ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) AS avg_spend, false AS is_suppressed
    FROM purchases p CROSS JOIN privacy_rules r GROUP BY p.city, r.min_customers HAVING COUNT(DISTINCT p.customer_id) > r.min_customers ORDER BY p.city;
    """)])


# ------------------------------------------------------------------ 8. Workflow
def _routing(rng, t):
    rows = []
    for i in range(1, ri(rng, 30, 44)):
        conf = round(float(rng.uniform(0.4, 0.99)), 2)
        rows.append((i, conf, ri(rng, 1, 60) * 100000, bool(rng.random() < conf)))
    n = len(rows)
    rows += [(n + 1, 0.9, 1000000, False), (n + 2, 0.97, 5000000, True), (n + 3, 0.98, 5500000, False), (n + 4, 0.6, 700000, False), (n + 5, 0.59, 400000, False)]
    return {"ai_decisions": rows, "routing_rules": [(0.9, 0.6, 5000000)]}


P813 = A(
    "813", "human-in-the-loop", "Route Decisions to the Right Reviewer", "Phân luồng: khi nào cần người duyệt?", "medium",
    "Kite Commerce lets an AI model propose refund decisions. The policy defines three routes, and **large refunds always need a person**, however "
    "confident the model is.",
    "Kite Commerce cho mô hình AI đề xuất quyết định hoàn tiền. Quy định chia ba luồng xử lý, và **khoản hoàn tiền lớn luôn cần người duyệt**, dù "
    "mô hình tự tin đến đâu.",
    {"ai_decisions": [("case_id", "INTEGER", "refund request", "yêu cầu hoàn tiền"), ("confidence", "NUMERIC", "score of the model, 0 to 1", "điểm tin cậy của mô hình, từ 0 đến 1"), ("amount", "INTEGER", "refund (VND)", "số tiền hoàn (VND)"), ("is_correct", "BOOLEAN", "decision was right (checked later)", "quyết định đúng (kiểm tra sau)")],
     "routing_rules": [("auto_min", "NUMERIC", "lowest confidence for automatic handling (one row)", "điểm thấp nhất để tự động (bảng một dòng)"), ("review_min", "NUMERIC", "lowest confidence for a review", "điểm thấp nhất để đưa đi duyệt"), ("review_amount", "INTEGER", "from this amount a person must review", "từ số tiền này phải có người duyệt")]},
    _routing,
    ["`route` = 'manual' when `confidence` < `review_min`.", "Otherwise 'auto' when `confidence` ≥ `auto_min` **and** `amount` < `review_amount`. All remaining cases are 'review'.",
     "Per `route`: `cases`, `amount` (total), `error_rate` = % of cases where the decision was wrong (2 decimals)."],
    ["`route` = 'manual' khi `confidence` < `review_min`.", "Ngược lại là 'auto' khi `confidence` ≥ `auto_min` **và** `amount` < `review_amount`. Các trường hợp còn lại là 'review'.",
     "Theo `route`: `cases`, `amount` (tổng tiền), `error_rate` = % trường hợp mô hình quyết định sai (2 chữ số)."],
    [("route", "'auto', 'review' or 'manual'", "'auto', 'review' hoặc 'manual'"), ("cases", "number of cases", "số trường hợp"), ("amount", "total refund", "tổng tiền hoàn"), ("error_rate", "% wrong decisions", "% quyết định sai")],
    """
    WITH r AS (
        SELECT CASE WHEN d.confidence < p.review_min THEN 'manual'
                    WHEN d.confidence >= p.auto_min AND d.amount < p.review_amount THEN 'auto'
                    ELSE 'review' END AS route,
               d.amount, d.is_correct
        FROM ai_decisions d
        CROSS JOIN routing_rules p
    )
    SELECT route, COUNT(*) AS cases, SUM(amount) AS amount,
           ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate
    FROM r
    GROUP BY route
    ORDER BY route;
    """,
    """
    WITH r AS (
        SELECT CASE WHEN d.confidence >= p.auto_min THEN 'auto'
                    WHEN d.confidence >= p.review_min OR d.amount >= p.review_amount THEN 'review'
                    ELSE 'manual' END AS route,
               d.amount, d.is_correct
        FROM ai_decisions d
        CROSS JOIN routing_rules p
    )
    SELECT route, COUNT(*) AS cases, SUM(amount) AS amount,
           ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate
    FROM r
    GROUP BY route
    ORDER BY route;
    """,
    "tests confidence before the amount, so large refunds are approved automatically", "xét điểm tin cậy trước số tiền nên khoản hoàn lớn được duyệt tự động",
    ["A CASE stops at the first true condition: order is part of the policy.", "Write the automatic route with both conditions.", "Test the boundaries: confidence exactly 0.90 and amount exactly at the limit."],
    ["CASE dừng ở điều kiện đúng đầu tiên: thứ tự chính là một phần của quy định.", "Viết luồng tự động với đủ cả hai điều kiện.", "Kiểm tra các biên: confidence đúng 0.90 và số tiền đúng bằng ngưỡng."],
    "Would you raise or lower `auto_min` after seeing the error rate of the automatic route? What else would you need to know?",
    "Khi thấy error rate của luồng tự động, bạn sẽ tăng hay giảm `auto_min`? Bạn cần biết thêm điều gì?",
    ["human-in-the-loop", "case-when"], "By `route` A→Z.", "Theo `route` A→Z.",
    [("strict", "uses > at the limits", "dùng > tại các ngưỡng", """
    WITH r AS (SELECT CASE WHEN d.confidence <= p.review_min THEN 'manual' WHEN d.confidence > p.auto_min AND d.amount <= p.review_amount THEN 'auto' ELSE 'review' END AS route, d.amount, d.is_correct
               FROM ai_decisions d CROSS JOIN routing_rules p)
    SELECT route, COUNT(*) AS cases, SUM(amount) AS amount, ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate FROM r GROUP BY route ORDER BY route;
    """)])


def _roi(rng, t):
    rows, n = [], 0
    base = {"Dashboard notes": 60, "Data cleaning": 90, "SQL drafting": 45}
    for ty, b in base.items():
        for _ in range(ri(rng, 5, 9)):
            n += 1
            rw = ri(rng, 15, 70) if rng.random() < 0.4 else None
            rows.append((n, ty, b + ri(rng, -10, 20), ri(rng, 5, 20), ri(rng, 5, 20), rw))
        n += 1
        rows.append((n, ty, b, 10, 10, 30))
    return {"ai_tasks": rows, "cost_settings": [(ri(rng, 12, 25) * 10000, ri(rng, 3, 9) * 50000)]}  # low enough that one type of work pays off


P814 = A(
    "814", "ai-assistant-roi", "Capstone: Is the AI Assistant Worth It?", "Capstone: trợ lý AI có đáng tiền không?", "hard",
    "After three months, the CFO of Kite Commerce asks whether the AI assistant pays off. Each task records the usual manual time, the time spent with the "
    "assistant, the time spent checking the result, and the rework when the output was wrong (NULL = no rework).",
    "Sau ba tháng, CFO của Kite Commerce hỏi trợ lý AI có đáng tiền không. Mỗi công việc ghi lại thời gian làm thủ công thông thường, thời gian làm với "
    "trợ lý, thời gian kiểm tra kết quả và thời gian làm lại khi đầu ra sai (NULL = không phải làm lại).",
    {"ai_tasks": [("task_id", "INTEGER", "task", "công việc"), ("task_type", "TEXT", "type of work", "loại công việc"), ("manual_min", "INTEGER", "usual minutes without AI", "số phút khi làm thủ công"), ("ai_min", "INTEGER", "minutes with the assistant", "số phút làm với trợ lý"),
                  ("review_min", "INTEGER", "minutes to check the result", "số phút kiểm tra kết quả"), ("rework_min", "INTEGER", "minutes to redo wrong output, may be NULL", "số phút làm lại, có thể NULL")],
     "cost_settings": [("hourly_cost", "INTEGER", "cost of one analyst hour (VND, one row)", "chi phí một giờ làm việc (VND, bảng một dòng)"), ("licence_cost", "INTEGER", "licence cost per task type (VND)", "chi phí bản quyền cho mỗi loại công việc (VND)")]},
    _roi,
    ["Minutes saved per task = `manual_min` − `ai_min` − `review_min` − `rework_min` (NULL rework counts as 0).", "Per `task_type`: `tasks`, `net_hours` = saved minutes / 60 (2 decimals).",
     "`net_value` = saved minutes / 60 × `hourly_cost` − `licence_cost`, rounded to 0 decimals (use the unrounded hours).", "`rework_rate` = % of tasks with rework (2 decimals)."],
    ["Số phút tiết kiệm mỗi việc = `manual_min` − `ai_min` − `review_min` − `rework_min` (rework NULL tính là 0).", "Theo `task_type`: `tasks`, `net_hours` = số phút tiết kiệm / 60 (2 chữ số).",
     "`net_value` = số phút tiết kiệm / 60 × `hourly_cost` − `licence_cost`, làm tròn đến hàng đơn vị (dùng số giờ chưa làm tròn).", "`rework_rate` = % công việc phải làm lại (2 chữ số)."],
    [("task_type", "type of work", "loại công việc"), ("tasks", "number of tasks", "số công việc"), ("net_hours", "hours really saved", "số giờ thực sự tiết kiệm"), ("net_value", "value after the licence (VND)", "giá trị sau khi trừ bản quyền (VND)"), ("rework_rate", "% of tasks redone", "% công việc phải làm lại")],
    """
    WITH s AS (
        SELECT task_type, rework_min, manual_min - ai_min - review_min - COALESCE(rework_min, 0) AS saved_min
        FROM ai_tasks
    )
    SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.saved_min) / 60.0, 2) AS net_hours,
           ROUND(SUM(s.saved_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value,
           ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
    FROM s
    CROSS JOIN cost_settings c
    GROUP BY s.task_type, c.hourly_cost, c.licence_cost
    ORDER BY net_value DESC, s.task_type;
    """,
    """
    WITH s AS (
        SELECT task_type, rework_min, manual_min - ai_min - review_min - rework_min AS saved_min
        FROM ai_tasks
    )
    SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.saved_min) / 60.0, 2) AS net_hours,
           ROUND(SUM(s.saved_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value,
           ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
    FROM s
    CROSS JOIN cost_settings c
    GROUP BY s.task_type, c.hourly_cost, c.licence_cost
    ORDER BY net_value DESC, s.task_type;
    """,
    "a NULL rework makes the saving NULL, so successful tasks are left out of the sum", "rework NULL khiến số phút tiết kiệm thành NULL nên các việc làm tốt bị loại khỏi tổng",
    ["Any arithmetic with NULL gives NULL, and SUM skips it silently.", "COALESCE the rework to 0 before subtracting.", "COUNT(rework_min) counts only the tasks that were redone."],
    ["Phép tính với NULL cho ra NULL, và SUM âm thầm bỏ qua dòng đó.", "Đổi rework về 0 bằng COALESCE trước khi trừ.", "COUNT(rework_min) chỉ đếm những việc phải làm lại."],
    "Write the recommendation for the CFO in three sentences: where to keep the assistant, where to stop, and what to measure next.",
    "Viết đề xuất cho CFO trong ba câu: giữ trợ lý ở đâu, dừng ở đâu và cần đo thêm điều gì.",
    ["roi", "null-handling", "capstone"], "By `net_value` descending, then `task_type` A→Z.", "Theo `net_value` giảm dần, rồi `task_type` A→Z.",
    [("no_rework", "ignores the rework time", "bỏ qua thời gian làm lại", """
    SELECT s.task_type, COUNT(*) AS tasks, ROUND(SUM(s.manual_min - s.ai_min - s.review_min) / 60.0, 2) AS net_hours,
           ROUND(SUM(s.manual_min - s.ai_min - s.review_min) / 60.0 * c.hourly_cost - c.licence_cost, 0) AS net_value, ROUND(COUNT(s.rework_min) * 100.0 / COUNT(*), 2) AS rework_rate
    FROM ai_tasks s CROSS JOIN cost_settings c GROUP BY s.task_type, c.hourly_cost, c.licence_cost ORDER BY net_value DESC, s.task_type;
    """)])


TOPIC_PROBLEMS = {
    "ai-llm-foundations": [P801],
    "ai-prompt-engineering": [P802],
    "ai-assisted-sql": [P803, P804, P805],
    "ai-data-cleaning": [P806, P807],
    "ai-eda-insight": [P808, P809],
    "ai-validation": [P810, P811],
    "ai-privacy-governance": [P812],
    "ai-workflow": [P813, P814],
}
