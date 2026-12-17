# scripts/authoring/sqlx_strings.py
"""SQL Fundamentals, topic "Strings, NULLs & Casting": sql-231 … sql-238.
Fictional company: LeadHub, a training center that collects sign-up leads from ads (all data invented)."""

from __future__ import annotations

from datetime import timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-strings-nulls-casting"

CTX_EN = ("You are a Data Analyst at LeadHub, a fictional training center. Sign-up forms from ads and the website land in "
          "`leads` exactly as people typed them: extra spaces, mixed case, missing values.")
CTX_VI = ("Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập. Form đăng ký từ quảng cáo và website đổ vào bảng "
          "`leads` đúng như người dùng gõ: thừa khoảng trắng, lẫn hoa thường, thiếu dữ liệu.")

FIRST = ["an", "Binh", "CHI", "dung", "Giang", "ha", "Khanh", "LAN", "minh", "Nam", "phuong", "Quan", "thao", "Vy"]
LAST = ["nguyen", "Tran", "LE", "pham", "Hoang", "vo", "Dang", "bui", "Nguyen", "NGUYEN"]
CITIES = ["Ha Noi", "ho chi minh", " Da Nang", "HAI PHONG", "Can Tho ", None]
SOURCES = ["Facebook Ads", "facebook ads", "Google Ads", "Website", "TikTok Ads", "Referral", None]
DOMAINS = ["gmail.com", "Gmail.com", "yahoo.com", "outlook.com", "GMAIL.COM", "lydemo.edu.vn"]

LEADS = [("lead_id", "INTEGER", "lead id", "mã lead"),
         ("full_name", "TEXT", "name as typed (spaces and case not cleaned)", "họ tên như người dùng gõ (chưa làm sạch khoảng trắng, hoa thường)"),
         ("email", "TEXT", "email as typed; NULL or blank when not given", "email như người dùng gõ; NULL hoặc trống khi không điền"),
         ("phone", "TEXT", "phone as typed; NULL when not given", "số điện thoại như người dùng gõ; NULL khi không điền"),
         ("source", "TEXT", "where the lead came from; NULL when unknown", "nguồn của lead; NULL khi không rõ"),
         ("city", "TEXT", "city as typed; NULL when not given", "thành phố như người dùng gõ; NULL khi không điền"),
         ("budget", "TEXT", "monthly budget typed in a text box, e.g. '1,500,000', ' 800000 ', blank or NULL",
          "ngân sách/tháng gõ vào ô chữ, ví dụ '1,500,000', ' 800000 ', trống hoặc NULL"),
         ("created_on", "DATE", "day the lead was created", "ngày tạo lead")]


def _name(rng):
    n = f"{pick(rng, LAST)} {pick(rng, FIRST)}"
    if rng.random() < 0.3:
        n = "  " + n
    if rng.random() < 0.3:
        n = n + " "
    if rng.random() < 0.2:
        n = n.replace(" ", "  ", 1)
    return n


def _phone(rng):
    if rng.random() < 0.15:
        return None
    digits = "9" + "".join(str(ri(rng, 0, 9)) for _ in range(8))
    style = pick(rng, ["0{}", "+84{}", "84{}", "0{} ", "(0{})"])
    s = style.format(digits)
    if rng.random() < 0.4:
        s = s[:4] + " " + s[4:7] + " " + s[7:]
    if rng.random() < 0.1:
        s = s[:-2]  # too short: invalid
    return s


def _leads(rng, t, n_small=(14, 18), n_big=(80, 140)):
    rows = []
    start = d("2026-02-01")
    for k in range(1, size(t, n_small, n_big, rng) + 1):
        nm = _name(rng)
        r = rng.random()
        if r < 0.15:
            email = None
        elif r < 0.25:
            email = pick(rng, [" ", "  "])  # blank (a CSV cell cannot hold '' apart from NULL)
        else:
            user = nm.strip().split()[-1].lower() + str(ri(rng, 1, 99))
            email = f"{user}@{pick(rng, DOMAINS)}"
            if rng.random() < 0.25:
                email = " " + email.upper() if rng.random() < 0.5 else email + " "
        b = rng.random()
        if b < 0.15:
            budget = None
        elif b < 0.27:
            budget = pick(rng, [" ", "   "])
        else:
            v = ri(rng, 3, 40) * 100000
            budget = pick(rng, [f"{v:,}", str(v), f" {v} ", f"{v:,} "])
        rows.append((k, nm, email, _phone(rng), pick(rng, SOURCES), pick(rng, CITIES), budget,
                     iso(start + timedelta(days=ri(rng, 0, 40)))))
    return rows


# ---------------------------------------------------------------- 231 COALESCE contact


def _m231(rng, t):
    return {"leads": _leads(rng, t)}


P231 = S(
    "231", "best-contact-with-coalesce", "Best Contact with COALESCE", "Kênh liên hệ với COALESCE", "easy",
    CTX_EN + " The sales team calls or emails each lead using the best contact available.",
    CTX_VI + " Đội sales gọi hoặc email cho từng lead bằng kênh liên hệ tốt nhất đang có.",
    {"leads": LEADS}, _m231,
    ["`contact`: the email (spaces at both ends removed) if there is one; otherwise the phone as stored; otherwise the text `'no contact'`. "
     "A blank email (only spaces) counts as **no email**: `NULLIF(TRIM(email), '')` turns it into NULL.",
     "`source`: the lead source, or `'Unknown'` when it is NULL."],
    ["`contact`: email (đã bỏ khoảng trắng hai đầu) nếu có; nếu không thì số điện thoại như trong bảng; nếu không có cả hai thì chữ `'no contact'`. "
     "Email trống (chỉ có khoảng trắng) được coi là **không có email**: `NULLIF(TRIM(email), '')` đổi nó thành NULL.",
     "`source`: nguồn lead, hoặc `'Unknown'` khi NULL."],
    [("lead_id", "lead id", "mã lead"), ("contact", "email, else phone, else 'no contact'", "email, nếu không thì phone, nếu không thì 'no contact'"),
     ("source", "source or 'Unknown'", "nguồn hoặc 'Unknown'")],
    sql("""
        SELECT
            lead_id,
            COALESCE(NULLIF(TRIM(email), ''), phone, 'no contact') AS contact,
            COALESCE(source, 'Unknown')                       AS source
        FROM leads
        ORDER BY lead_id;
    """),
    [W("blank_email_kept", "keeps a blank email as the contact", "giữ email trống làm kênh liên hệ",
       sql("SELECT lead_id, COALESCE(TRIM(email), phone, 'no contact') AS contact, COALESCE(source, 'Unknown') AS source FROM leads ORDER BY lead_id;")),
     W("phone_first", "tries the phone before the email", "ưu tiên số điện thoại trước email",
       sql("SELECT lead_id, COALESCE(phone, NULLIF(TRIM(email), ''), 'no contact') AS contact, COALESCE(source, 'Unknown') AS source FROM leads ORDER BY lead_id;")),
     W("concat_null", "joins email and phone with ||: one NULL makes the whole contact NULL",
       "nối email và phone bằng ||: chỉ cần một NULL là cả contact thành NULL",
       sql("SELECT lead_id, email || ' / ' || phone AS contact, COALESCE(source, 'Unknown') AS source FROM leads ORDER BY lead_id;"))],
    ["`COALESCE(a, b, c)` returns the first argument that is not NULL.",
     "`NULLIF(TRIM(email), '')` returns NULL when the email is blank, so COALESCE moves on to the phone.",
     "A constant as the last argument is the fallback."],
    ["`COALESCE(a, b, c)` trả về đối số đầu tiên khác NULL.",
     "`NULLIF(TRIM(email), '')` trả về NULL khi email trống, nên COALESCE chuyển sang phone.",
     "Một hằng số ở cuối là giá trị dự phòng."],
    "How many leads can the sales team not contact at all, and which source produces them?",
    "Có bao nhiêu lead hoàn toàn không liên hệ được, và chúng đến từ nguồn nào?",
    tags=["coalesce", "nullif", "null"], sort_en="By `lead_id` ascending.", sort_vi="Theo `lead_id` tăng dần.",
)

# ---------------------------------------------------------------- 232 NULLIF safe division

CAMPAIGNS = [("campaign", "TEXT", "campaign name", "tên chiến dịch"),
             ("clicks", "INTEGER", "ad clicks (can be 0)", "số click quảng cáo (có thể bằng 0)"),
             ("signups", "INTEGER", "leads created (can be 0)", "số lead tạo ra (có thể bằng 0)"),
             ("spend", "INTEGER", "ad spend (VND)", "chi phí quảng cáo (VND)")]


def _m232(rng, t):
    rows = []
    for k in range(1, size(t, (8, 10), (25, 45), rng) + 1):
        clicks = 0 if rng.random() < 0.15 else ri(rng, 20, 900)
        signups = 0 if clicks == 0 or rng.random() < 0.15 else ri(rng, 1, max(1, clicks // 6))
        rows.append((f"CMP-{k:03d}", clicks, signups, ri(rng, 5, 200) * 50000))
    return {"campaigns": rows}


P232 = S(
    "232", "safe-division-with-nullif", "Safe Division with NULLIF", "Chia an toàn với NULLIF", "easy",
    CTX_EN.replace("Sign-up forms", "Each ad campaign's results are in `campaigns`. Sign-up forms"),
    CTX_VI.replace("Form đăng ký", "Kết quả từng chiến dịch quảng cáo nằm trong bảng `campaigns`. Form đăng ký"),
    {"campaigns": CAMPAIGNS}, _m232,
    ["`signup_rate` = signups / clicks × 100, rounded to 2 decimals; **NULL** when clicks = 0 (never 0, never an error).",
     "`cost_per_signup` = spend / signups, rounded to 0 decimals; **NULL** when signups = 0."],
    ["`signup_rate` = signups / clicks × 100, làm tròn 2 chữ số; **NULL** khi clicks = 0 (không phải 0, không báo lỗi).",
     "`cost_per_signup` = spend / signups, làm tròn 0 chữ số; **NULL** khi signups = 0."],
    [("campaign", "campaign name", "tên chiến dịch"), ("signup_rate", "signups per 100 clicks, 2 decimals", "số lead trên 100 click, 2 chữ số"),
     ("cost_per_signup", "spend per signup, 0 decimals", "chi phí mỗi lead, 0 chữ số")],
    sql("""
        SELECT
            campaign,
            ROUND(signups * 100.0 / NULLIF(clicks, 0), 2)  AS signup_rate,
            ROUND(spend::numeric / NULLIF(signups, 0), 0)  AS cost_per_signup
        FROM campaigns
        ORDER BY campaign;
    """),
    [W("zero_instead_of_null", "returns 0 instead of NULL when there is nothing to divide by", "trả về 0 thay vì NULL khi mẫu số bằng 0",
       sql("""
           SELECT campaign,
                  CASE WHEN clicks = 0 THEN 0 ELSE ROUND(signups * 100.0 / clicks, 2) END AS signup_rate,
                  CASE WHEN signups = 0 THEN 0 ELSE ROUND(spend::numeric / signups, 0) END AS cost_per_signup
           FROM campaigns ORDER BY campaign;
       """)),
     W("integer_division", "signups * 100 / clicks is an integer division", "signups * 100 / clicks là phép chia số nguyên",
       sql("""
           SELECT campaign, ROUND(signups * 100 / NULLIF(clicks, 0), 2) AS signup_rate,
                  ROUND(spend / NULLIF(signups, 0), 0) AS cost_per_signup
           FROM campaigns ORDER BY campaign;
       """)),
     W("rate_inverted", "divides clicks by signups", "lấy clicks chia signups",
       sql("""
           SELECT campaign, ROUND(clicks * 100.0 / NULLIF(signups, 0), 2) AS signup_rate,
                  ROUND(spend::numeric / NULLIF(signups, 0), 0) AS cost_per_signup
           FROM campaigns ORDER BY campaign;
       """))],
    ["`NULLIF(x, 0)` turns 0 into NULL, and anything divided by NULL is NULL: no division-by-zero error.",
     "Use `100.0` or `::numeric` so PostgreSQL does not truncate an integer division.", "Round at the end."],
    ["`NULLIF(x, 0)` đổi 0 thành NULL, và chia cho NULL ra NULL: không còn lỗi chia cho 0.",
     "Dùng `100.0` hoặc `::numeric` để PostgreSQL không cắt phần thập phân của phép chia số nguyên.", "Làm tròn ở bước cuối."],
    "Which campaigns are cheap per lead, and which spend money without any sign-up?",
    "Chiến dịch nào có chi phí mỗi lead rẻ, chiến dịch nào tiêu tiền mà không có lead nào?",
    tags=["nullif", "division", "rounding"], sort_en="By `campaign` ascending.", sort_vi="Theo `campaign` tăng dần.",
)

# ---------------------------------------------------------------- 233 email domains


def _m233(rng, t):
    return {"leads": _leads(rng, t, (16, 20), (90, 150))}


P233 = S(
    "233", "leads-by-email-domain", "Leads by Email Domain", "Lead theo tên miền email", "easy",
    CTX_EN, CTX_VI, {"leads": LEADS}, _m233,
    ["`domain`: the part after `@` of the email, trimmed and in lowercase (`' AN5@GMAIL.COM'` → `gmail.com`).",
     "Leads whose email is NULL or blank (only spaces) are left out.", "`leads`: number of leads per domain."],
    ["`domain`: phần sau `@` của email, đã bỏ khoảng trắng và viết thường (`' AN5@GMAIL.COM'` → `gmail.com`).",
     "Bỏ các lead có email NULL hoặc rỗng (sau khi bỏ khoảng trắng).", "`leads`: số lead theo từng domain."],
    [("domain", "lowercase email domain", "domain email viết thường"), ("leads", "number of leads", "số lead")],
    sql("""
        SELECT
            SPLIT_PART(LOWER(TRIM(email)), '@', 2) AS domain,
            COUNT(*)                               AS leads
        FROM leads
        WHERE NULLIF(TRIM(email), '') IS NOT NULL
        GROUP BY 1
        ORDER BY leads DESC, domain;
    """),
    [W("case_sensitive", "does not lowercase: Gmail.com and gmail.com stay apart", "không đổi chữ thường: Gmail.com và gmail.com bị tách riêng",
       sql("""
           SELECT SPLIT_PART(TRIM(email), '@', 2) AS domain, COUNT(*) AS leads FROM leads
           WHERE NULLIF(TRIM(email), '') IS NOT NULL GROUP BY 1 ORDER BY leads DESC, domain;
       """)),
     W("empty_kept", "keeps blank emails as an empty domain", "giữ email trống thành một domain rỗng",
       sql("""
           SELECT SPLIT_PART(LOWER(TRIM(email)), '@', 2) AS domain, COUNT(*) AS leads FROM leads
           WHERE email IS NOT NULL GROUP BY 1 ORDER BY leads DESC, domain;
       """)),
     W("no_trim", "does not trim: a trailing space stays in the domain", "không TRIM: khoảng trắng cuối vẫn nằm trong domain",
       sql("""
           SELECT SPLIT_PART(LOWER(email), '@', 2) AS domain, COUNT(*) AS leads FROM leads
           WHERE NULLIF(TRIM(email), '') IS NOT NULL GROUP BY 1 ORDER BY leads DESC, domain;
       """))],
    ["Clean first: `LOWER(TRIM(email))`.", "`SPLIT_PART(text, '@', 2)` returns the second piece after splitting on `@`.",
     "Filter out NULL and empty emails with `NULLIF(TRIM(email), '') IS NOT NULL`, then count per domain."],
    ["Làm sạch trước: `LOWER(TRIM(email))`.", "`SPLIT_PART(text, '@', 2)` trả về phần thứ hai sau khi tách theo `@`.",
     "Bỏ email NULL và rỗng bằng `NULLIF(TRIM(email), '') IS NOT NULL`, rồi đếm theo domain."],
    "Do most leads use a personal mailbox, and do any come from a company or school domain worth a B2B offer?",
    "Phần lớn lead dùng email cá nhân hay có domain công ty, trường học đáng để chào gói B2B?",
    tags=["split-part", "lower", "trim", "string-functions"],
    sort_en="By `leads` descending, then `domain` ascending.", sort_vi="Theo `leads` giảm dần, rồi `domain` tăng dần.",
)

# ---------------------------------------------------------------- 234 ILIKE search


def _m234(rng, t):
    return {"leads": _leads(rng, t, (18, 22), (90, 150))}


P234 = S(
    "234", "search-leads-with-ilike", "Search Leads with ILIKE", "Tìm lead với ILIKE", "easy",
    CTX_EN + " A sales rep asks for every lead whose name contains **nguyen** and who came from a **Facebook** ad.",
    CTX_VI + " Một bạn sales cần mọi lead có tên chứa **nguyen** và đến từ quảng cáo **Facebook**.",
    {"leads": LEADS}, _m234,
    ["Keep leads whose `full_name` contains `nguyen` in **any** letter case (`Nguyen`, `NGUYEN`, `nguyen`).",
     "and whose `source` starts with `facebook` in any letter case (`Facebook Ads`, `facebook ads`).",
     "`clean_name`: `full_name` with the spaces at both ends removed and every word capitalised (`INITCAP(TRIM(...))`)."],
    ["Giữ các lead có `full_name` chứa `nguyen` ở **mọi** kiểu hoa thường (`Nguyen`, `NGUYEN`, `nguyen`).",
     "và có `source` bắt đầu bằng `facebook` ở mọi kiểu hoa thường (`Facebook Ads`, `facebook ads`).",
     "`clean_name`: `full_name` đã bỏ khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ (`INITCAP(TRIM(...))`)."],
    [("lead_id", "lead id", "mã lead"), ("clean_name", "trimmed, capitalised name", "tên đã trim và viết hoa chữ đầu"),
     ("source", "source as stored", "nguồn như trong bảng")],
    sql("""
        SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source
        FROM leads
        WHERE full_name ILIKE '%nguyen%'
          AND source ILIKE 'facebook%'
        ORDER BY lead_id;
    """),
    [W("like_case_sensitive", "LIKE is case-sensitive: misses NGUYEN and facebook ads", "LIKE phân biệt hoa thường: bỏ sót NGUYEN và facebook ads",
       sql("""
           SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source FROM leads
           WHERE full_name LIKE '%Nguyen%' AND source LIKE 'Facebook%' ORDER BY lead_id;
       """)),
     W("or_instead_of_and", "OR between the two conditions", "dùng OR giữa hai điều kiện",
       sql("""
           SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source FROM leads
           WHERE full_name ILIKE '%nguyen%' OR source ILIKE 'facebook%' ORDER BY lead_id;
       """)),
     W("source_like", "ILIKE for the name but plain LIKE for the source: misses 'facebook ads'",
       "dùng ILIKE cho tên nhưng LIKE cho source: bỏ sót 'facebook ads'",
       sql("""
           SELECT lead_id, INITCAP(TRIM(full_name)) AS clean_name, source FROM leads
           WHERE full_name ILIKE '%nguyen%' AND source LIKE 'Facebook%' ORDER BY lead_id;
       """))],
    ["`ILIKE` is the case-insensitive LIKE of PostgreSQL; `%` matches any text.",
     "Contains → `'%nguyen%'`; starts with → `'facebook%'`.", "Clean the displayed name with `INITCAP(TRIM(full_name))`."],
    ["`ILIKE` là LIKE không phân biệt hoa thường của PostgreSQL; `%` khớp với chuỗi bất kỳ.",
     "Chứa → `'%nguyen%'`; bắt đầu bằng → `'facebook%'`.", "Làm sạch tên hiển thị bằng `INITCAP(TRIM(full_name))`."],
    "How much of the list would a case-sensitive search have missed?",
    "Một phép tìm phân biệt hoa thường sẽ bỏ sót bao nhiêu lead?",
    tags=["ilike", "like", "initcap", "string-functions"], sort_en="By `lead_id` ascending.", sort_vi="Theo `lead_id` tăng dần.",
)

# ---------------------------------------------------------------- 235 budget text -> numeric


def _m235(rng, t):
    return {"leads": _leads(rng, t, (18, 22), (90, 150))}


P235 = S(
    "235", "budget-text-to-number", "Budget from Text to Number", "Đổi ngân sách từ chữ sang số", "medium",
    CTX_EN, CTX_VI, {"leads": LEADS}, _m235,
    ["Convert `budget` to a number: remove spaces at both ends and the thousands separators `,`, then CAST to NUMERIC. "
     "A blank text (only spaces) means **unknown** (NULL), **not** 0.",
     "Per `source` (NULL source → `'Unknown'`): `leads` = all leads, `with_budget` = leads with a known budget, "
     "`avg_budget` = average of the known budgets, rounded to 0 decimals."],
    ["Đổi `budget` sang số: bỏ khoảng trắng hai đầu và dấu phân cách hàng nghìn `,`, rồi CAST sang NUMERIC. "
     "Chuỗi trống (chỉ có khoảng trắng) nghĩa là **không rõ** (NULL), **không phải** 0.",
     "Theo `source` (source NULL → `'Unknown'`): `leads` = mọi lead, `with_budget` = số lead có ngân sách, "
     "`avg_budget` = trung bình các ngân sách đã biết, làm tròn 0 chữ số."],
    [("source", "source or 'Unknown'", "nguồn hoặc 'Unknown'"), ("leads", "all leads", "mọi lead"),
     ("with_budget", "leads with a known budget", "lead có ngân sách"), ("avg_budget", "average known budget, 0 decimals", "ngân sách trung bình, 0 chữ số")],
    sql("""
        WITH b AS (
            SELECT
                COALESCE(source, 'Unknown')                             AS source,
                NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric      AS budget_vnd
            FROM leads
        )
        SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
        FROM b
        GROUP BY source
        ORDER BY source;
    """),
    [W("empty_as_zero", "treats an empty budget as 0, which pulls the average down", "coi ngân sách rỗng là 0, kéo trung bình xuống",
       sql("""
           WITH b AS (SELECT COALESCE(source, 'Unknown') AS source,
                             COALESCE(NULLIF(REPLACE(TRIM(budget), ',', ''), ''), '0')::numeric AS budget_vnd FROM leads)
           SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
           FROM b GROUP BY source ORDER BY source;
       """)),
     W("count_star", "with_budget counts every lead", "with_budget đếm mọi lead",
       sql("""
           WITH b AS (SELECT COALESCE(source, 'Unknown') AS source, NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric AS budget_vnd FROM leads)
           SELECT source, COUNT(*) AS leads, COUNT(*) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
           FROM b GROUP BY source ORDER BY source;
       """)),
     W("null_source_dropped", "keeps NULL as the source instead of 'Unknown'", "để source NULL thay vì 'Unknown'",
       sql("""
           WITH b AS (SELECT source, NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric AS budget_vnd FROM leads)
           SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
           FROM b GROUP BY source ORDER BY source;
       """))],
    ["Clean the text: `TRIM` the spaces, `REPLACE(…, ',', '')` the separators.",
     "`NULLIF(…, '')` turns an empty text into NULL before the cast (casting `''` to numeric is an error).",
     "`COUNT(col)` and `AVG(col)` skip NULL, so unknown budgets do not count as 0."],
    ["Làm sạch chuỗi: `TRIM` khoảng trắng, `REPLACE(…, ',', '')` dấu phân cách.",
     "`NULLIF(…, '')` đổi chuỗi rỗng thành NULL trước khi CAST (ép `''` sang numeric sẽ báo lỗi).",
     "`COUNT(cột)` và `AVG(cột)` bỏ qua NULL, nên ngân sách không rõ không bị tính là 0."],
    "Which source brings leads with the biggest budget, and how many leads did not fill in a budget at all?",
    "Nguồn nào mang lại lead có ngân sách lớn nhất, và bao nhiêu lead không điền ngân sách?",
    tags=["cast", "replace", "nullif", "string-functions"], sort_en="By `source` ascending.", sort_vi="Theo `source` tăng dần.",
)

# ---------------------------------------------------------------- 236 CONCAT_WS labels


def _m236(rng, t):
    return {"leads": _leads(rng, t, (14, 18), (80, 130))}


P236 = S(
    "236", "mailing-labels-with-concat-ws", "Mailing Labels with CONCAT_WS", "Nhãn gửi thư với CONCAT_WS", "medium",
    CTX_EN + " The events team prints one name badge per lead.", CTX_VI + " Đội sự kiện in một bảng tên cho mỗi lead.",
    {"leads": LEADS}, _m236,
    ["`badge`: the clean name, then ` - `, then the clean city, e.g. `Nguyen An - Ha Noi`. "
     "Clean = spaces at both ends removed and every word capitalised (`INITCAP(TRIM(...))`).",
     "When the city is NULL the badge is only the name (no trailing ` - `).",
     "`name_length`: number of characters of the clean name."],
    ["`badge`: tên đã làm sạch, rồi ` - `, rồi thành phố đã làm sạch, ví dụ `Nguyen An - Ha Noi`. "
     "Làm sạch = bỏ khoảng trắng hai đầu và viết hoa chữ đầu mỗi từ (`INITCAP(TRIM(...))`).",
     "Khi city là NULL, badge chỉ có tên (không có ` - ` ở cuối).",
     "`name_length`: số ký tự của tên đã làm sạch."],
    [("lead_id", "lead id", "mã lead"), ("badge", "name - city", "tên - thành phố"), ("name_length", "characters in the clean name", "số ký tự của tên sạch")],
    sql("""
        SELECT
            lead_id,
            CONCAT_WS(' - ', INITCAP(TRIM(full_name)), INITCAP(TRIM(city))) AS badge,
            LENGTH(INITCAP(TRIM(full_name)))                                 AS name_length
        FROM leads
        ORDER BY lead_id;
    """),
    [W("pipe_concat", "|| with a NULL city makes the whole badge NULL", "|| với city NULL làm cả badge thành NULL",
       sql("""
           SELECT lead_id, INITCAP(TRIM(full_name)) || ' - ' || INITCAP(TRIM(city)) AS badge,
                  LENGTH(INITCAP(TRIM(full_name))) AS name_length FROM leads ORDER BY lead_id;
       """)),
     W("concat_dash", "CONCAT keeps ' - ' even when the city is NULL", "CONCAT vẫn giữ ' - ' khi city là NULL",
       sql("""
           SELECT lead_id, CONCAT(INITCAP(TRIM(full_name)), ' - ', INITCAP(TRIM(city))) AS badge,
                  LENGTH(INITCAP(TRIM(full_name))) AS name_length FROM leads ORDER BY lead_id;
       """)),
     W("length_raw", "measures the raw name with its spaces", "đo độ dài tên gốc còn khoảng trắng",
       sql("""
           SELECT lead_id, CONCAT_WS(' - ', INITCAP(TRIM(full_name)), INITCAP(TRIM(city))) AS badge,
                  LENGTH(full_name) AS name_length FROM leads ORDER BY lead_id;
       """))],
    ["`||` returns NULL as soon as one piece is NULL; `CONCAT` treats NULL as empty but keeps the separator you wrote.",
     "`CONCAT_WS(sep, a, b)` puts `sep` only between the pieces that are not NULL.", "`LENGTH` counts characters."],
    ["`||` trả về NULL ngay khi một phần là NULL; `CONCAT` coi NULL là rỗng nhưng vẫn giữ dấu phân cách bạn viết.",
     "`CONCAT_WS(sep, a, b)` chỉ đặt `sep` giữa các phần khác NULL.", "`LENGTH` đếm số ký tự."],
    "How many badges would have printed blank with a plain ||?",
    "Có bao nhiêu bảng tên sẽ bị in trống nếu dùng || thông thường?",
    tags=["concat-ws", "initcap", "string-functions", "null"], sort_en="By `lead_id` ascending.", sort_vi="Theo `lead_id` tăng dần.",
)

# ---------------------------------------------------------------- 237 boxes with CEIL

SHIPMENTS = [("shipment_id", "INTEGER", "shipment id", "mã lô hàng"),
             ("course_kits", "INTEGER", "number of course kits to send (can be 0)", "số bộ tài liệu cần gửi (có thể bằng 0)"),
             ("kits_per_box", "INTEGER", "kits that fit in one box", "số bộ vừa một thùng"),
             ("weight_kg", "NUMERIC(6,2)", "total weight in kg", "tổng khối lượng (kg)")]


def _m237(rng, t):
    rows = []
    for k in range(1, size(t, (10, 12), (40, 70), rng) + 1):
        per = pick(rng, [6, 8, 10, 12])
        kits = 0 if rng.random() < 0.1 else ri(rng, 1, 60)
        if rng.random() < 0.25 and kits:
            kits = per * ri(rng, 1, 4)  # exact multiples
        rows.append((k, kits, per, round(kits * 0.35 + ri(rng, 0, 90) / 100, 2)))
    return {"shipments": rows}


P237 = S(
    "237", "boxes-and-shipping-weight", "Boxes and Billable Weight", "Số thùng và khối lượng tính cước", "medium",
    "You are a Data Analyst at LeadHub, a fictional training center that mails printed course kits to its learners. "
    "Each shipment is a row of `shipments`.",
    "Bạn là Data Analyst tại LeadHub, một trung tâm đào tạo giả lập gửi bộ tài liệu in cho học viên. Mỗi lô gửi là một dòng của `shipments`.",
    {"shipments": SHIPMENTS}, _m237,
    ["`boxes`: number of boxes needed = course_kits / kits_per_box **rounded up** (13 kits, 6 per box → 3 boxes; 12 → 2; 0 → 0), integer.",
     "`billable_kg`: `weight_kg` rounded **up** to the next half kilogram (2.10 → 2.5; 2.50 → 2.5; 2.51 → 3.0).",
     "`fill_rate`: course_kits / (boxes × kits_per_box) × 100, rounded to 1 decimal; NULL when boxes = 0."],
    ["`boxes`: số thùng cần = course_kits / kits_per_box **làm tròn lên** (13 bộ, 6 bộ/thùng → 3 thùng; 12 → 2; 0 → 0), số nguyên.",
     "`billable_kg`: `weight_kg` làm tròn **lên** nửa kg gần nhất (2.10 → 2.5; 2.50 → 2.5; 2.51 → 3.0).",
     "`fill_rate`: course_kits / (boxes × kits_per_box) × 100, làm tròn 1 chữ số; NULL khi boxes = 0."],
    [("shipment_id", "shipment id", "mã lô"), ("boxes", "boxes, rounded up", "số thùng, làm tròn lên"),
     ("billable_kg", "weight rounded up to 0.5 kg", "khối lượng làm tròn lên 0.5 kg"), ("fill_rate", "% of box capacity used, 1 decimal", "% sức chứa đã dùng, 1 chữ số")],
    sql("""
        WITH b AS (
            SELECT shipment_id, course_kits, kits_per_box, weight_kg,
                   CEIL(course_kits::numeric / kits_per_box)::int AS boxes
            FROM shipments
        )
        SELECT
            shipment_id,
            boxes,
            CEIL(weight_kg * 2) / 2                                          AS billable_kg,
            ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1)  AS fill_rate
        FROM b
        ORDER BY shipment_id;
    """),
    [W("integer_division", "integer division rounds the boxes down", "chia số nguyên làm tròn xuống số thùng",
       sql("""
           WITH b AS (SELECT shipment_id, course_kits, kits_per_box, weight_kg, course_kits / kits_per_box AS boxes FROM shipments)
           SELECT shipment_id, boxes, CEIL(weight_kg * 2) / 2 AS billable_kg,
                  ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1) AS fill_rate FROM b ORDER BY shipment_id;
       """)),
     W("round_not_ceil", "ROUND instead of CEIL: 13 / 6 = 2.17 gives 2 boxes", "ROUND thay vì CEIL: 13 / 6 = 2.17 ra 2 thùng",
       sql("""
           WITH b AS (SELECT shipment_id, course_kits, kits_per_box, weight_kg, ROUND(course_kits::numeric / kits_per_box)::int AS boxes FROM shipments)
           SELECT shipment_id, boxes, CEIL(weight_kg * 2) / 2 AS billable_kg,
                  ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1) AS fill_rate FROM b ORDER BY shipment_id;
       """)),
     W("whole_kg", "rounds the weight up to a whole kilogram", "làm tròn khối lượng lên kg nguyên",
       sql("""
           WITH b AS (SELECT shipment_id, course_kits, kits_per_box, weight_kg, CEIL(course_kits::numeric / kits_per_box)::int AS boxes FROM shipments)
           SELECT shipment_id, boxes, CEIL(weight_kg) AS billable_kg,
                  ROUND(course_kits * 100.0 / NULLIF(boxes * kits_per_box, 0), 1) AS fill_rate FROM b ORDER BY shipment_id;
       """))],
    ["`CEIL(x)` rounds up; cast to numeric first so the division is not already truncated.",
     "To round up to a half: multiply by 2, `CEIL`, divide by 2.", "Protect the division with `NULLIF(…, 0)` for empty shipments."],
    ["`CEIL(x)` làm tròn lên; ép về numeric trước để phép chia không bị cắt sẵn.",
     "Làm tròn lên nửa đơn vị: nhân 2, `CEIL`, chia 2.", "Bảo vệ phép chia bằng `NULLIF(…, 0)` cho lô rỗng."],
    "How full are the boxes on average, and would a bigger box size save shipping cost?",
    "Thùng trung bình được lấp đầy bao nhiêu, và đổi sang thùng to hơn có tiết kiệm cước không?",
    tags=["ceil", "rounding", "cast", "nullif"], sort_en="By `shipment_id` ascending.", sort_vi="Theo `shipment_id` tăng dần.",
)

# ---------------------------------------------------------------- 238 phone normalization


def _m238(rng, t):
    return {"leads": _leads(rng, t, (16, 20), (90, 150))}


P238 = S(
    "238", "normalize-phone-numbers", "Normalize Phone Numbers", "Chuẩn hóa số điện thoại", "hard",
    CTX_EN + " Before importing leads into the call-center tool, phone numbers must follow one format.",
    CTX_VI + " Trước khi đưa lead vào phần mềm tổng đài, số điện thoại phải theo một định dạng.",
    {"leads": LEADS}, _m238,
    ["Only leads with a phone (`phone` not NULL).",
     "`phone_clean`: keep the digits only (`REGEXP_REPLACE(phone, '[^0-9]', '', 'g')`); if the result starts with `84`, "
     "replace that `84` with `0` (`+84 912 345 678` → `0912345678`).",
     "`is_valid`: `'yes'` when `phone_clean` has exactly 10 digits and starts with `0`, otherwise `'no'`."],
    ["Chỉ lấy lead có số điện thoại (`phone` khác NULL).",
     "`phone_clean`: chỉ giữ chữ số (`REGEXP_REPLACE(phone, '[^0-9]', '', 'g')`); nếu kết quả bắt đầu bằng `84` thì "
     "thay `84` đó bằng `0` (`+84 912 345 678` → `0912345678`).",
     "`is_valid`: `'yes'` khi `phone_clean` có đúng 10 chữ số và bắt đầu bằng `0`, ngược lại `'no'`."],
    [("lead_id", "lead id", "mã lead"), ("phone_clean", "digits only, 84 → 0", "chỉ chữ số, 84 → 0"), ("is_valid", "'yes' / 'no'", "'yes' / 'no'")],
    sql("""
        WITH p AS (
            SELECT lead_id, REGEXP_REPLACE(phone, '[^0-9]', '', 'g') AS digits
            FROM leads
            WHERE phone IS NOT NULL
        ), c AS (
            SELECT lead_id,
                   CASE WHEN digits LIKE '84%' THEN '0' || SUBSTRING(digits FROM 3) ELSE digits END AS phone_clean
            FROM p
        )
        SELECT lead_id, phone_clean,
               CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
        FROM c
        ORDER BY lead_id;
    """),
    [W("keep_84", "keeps the 84 country code", "giữ nguyên mã quốc gia 84",
       sql("""
           SELECT lead_id, REGEXP_REPLACE(phone, '[^0-9]', '', 'g') AS phone_clean,
                  CASE WHEN LENGTH(REGEXP_REPLACE(phone, '[^0-9]', '', 'g')) = 10 THEN 'yes' ELSE 'no' END AS is_valid
           FROM leads WHERE phone IS NOT NULL ORDER BY lead_id;
       """)),
     W("replace_all_84", "REPLACE removes every '84' in the number, not only the prefix", "REPLACE xóa mọi '84' trong số, không chỉ ở đầu",
       sql("""
           WITH c AS (SELECT lead_id, REPLACE(REGEXP_REPLACE(phone, '[^0-9]', '', 'g'), '84', '0') AS phone_clean FROM leads WHERE phone IS NOT NULL)
           SELECT lead_id, phone_clean, CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
           FROM c ORDER BY lead_id;
       """)),
     W("spaces_only", "removes only spaces, so '+' and brackets stay", "chỉ xóa khoảng trắng nên còn dấu '+' và ngoặc",
       sql("""
           WITH p AS (SELECT lead_id, REPLACE(phone, ' ', '') AS digits FROM leads WHERE phone IS NOT NULL),
                c AS (SELECT lead_id, CASE WHEN digits LIKE '84%' THEN '0' || SUBSTRING(digits FROM 3) ELSE digits END AS phone_clean FROM p)
           SELECT lead_id, phone_clean, CASE WHEN LENGTH(phone_clean) = 10 AND phone_clean LIKE '0%' THEN 'yes' ELSE 'no' END AS is_valid
           FROM c ORDER BY lead_id;
       """))],
    ["`REGEXP_REPLACE(phone, '[^0-9]', '', 'g')` deletes every character that is not a digit (`g` = all matches).",
     "Replace only the leading 84: test `LIKE '84%'` and rebuild with `'0' || SUBSTRING(digits FROM 3)`.",
     "Validate with LENGTH and a prefix test."],
    ["`REGEXP_REPLACE(phone, '[^0-9]', '', 'g')` xóa mọi ký tự không phải chữ số (`g` = mọi vị trí khớp).",
     "Chỉ thay 84 ở đầu: kiểm tra `LIKE '84%'` rồi ghép lại `'0' || SUBSTRING(digits FROM 3)`.",
     "Kiểm tra hợp lệ bằng LENGTH và điều kiện tiền tố."],
    "What share of the phone numbers would the call center reject, and do they come from one form?",
    "Tỉ lệ số điện thoại bị tổng đài từ chối là bao nhiêu, và có phải đều từ một form?",
    tags=["regexp-replace", "substring", "string-functions", "data-cleaning"], sort_en="By `lead_id` ascending.", sort_vi="Theo `lead_id` tăng dần.",
)

PROBLEMS = [P231, P232, P233, P234, P235, P236, P237, P238]
