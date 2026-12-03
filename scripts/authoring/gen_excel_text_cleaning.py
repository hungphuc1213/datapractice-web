# scripts/authoring/gen_excel_text_cleaning.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-text-functions-data-cleaning` (excel-501..510): Text Functions & Data Cleaning.

    python scripts/authoring/gen_excel_text_cleaning.py            # write problems/excel-text-functions-data-cleaning/
    python scripts/authoring/gen_excel_text_cleaning.py --check    # Univer vs pandas + traps (tools container)

Dataset: LeadFlow, an invented B2B software company. 15 leads (rows 2-16) typed by hand in a CRM: messy names,
emails with spaces, phones in four formats, codes to split, amounts stored as text…
Note: the grader trims leading/trailing spaces of text answers, so every TRIM trap relies on spaces INSIDE the text.
"""

from __future__ import annotations

import random
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, main, rowwise

TOPIC = {
    "slug": "excel-text-functions-data-cleaning",
    "title": "Text Functions & Data Cleaning",
    "order": 205,
    "course": "excel",
    "description": "TRIM, PROPER, UPPER/LOWER, LEFT/RIGHT/MID, FIND, SUBSTITUTE, TEXTBEFORE/TEXTAFTER, TEXTJOIN, VALUE: clean names, emails and phones, split codes, convert text to numbers.",
    "title_vi": "Hàm văn bản & làm sạch dữ liệu",
    "description_vi": "TRIM, PROPER, UPPER/LOWER, LEFT/RIGHT/MID, FIND, SUBSTITUTE, TEXTBEFORE/TEXTAFTER, TEXTJOIN, VALUE: làm sạch tên, email, số điện thoại, tách mã, đổi chữ thành số.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N = 15
ROWS = range(2, N + 2)
LAST = N + 1

FIRST = ["An", "Binh", "Chi", "Dung", "Giang", "Hai", "Khanh", "Lan", "Minh", "Nam", "Phuong", "Quan", "Thao", "Vy", "Tuan", "Yen"]
LASTN = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Vo", "Dang", "Bui", "Do", "Ngo"]
DOMAINS = ["gmail.com", "outlook.com", "acme.vn", "techcorp.io", "lotus.com.vn"]
CODES = [("VN", "HN"), ("VN", "HCM"), ("VN", "DN"), ("SG", "SGN"), ("TH", "BKK")]
TAGS = ["vip", "newsletter", "b2b", "webinar", "trial"]
SOURCES = ["facebook", "google", "linkedin", "tiktok", "email"]
CAMPAIGNS = ["summer26", "launch", "retarget", "blackfriday", "webinar9"]
MEDIUMS = ["cpc", "social", "organic", "newsletter"]

LEADS = Sheet(
    "leads",
    [
        Col("lead_id", "INTEGER", "Lead ID", "Mã lead"),
        Col("full_name", "TEXT", "First and last name as typed (case and spaces are messy)", "Họ tên như được gõ (hoa thường và khoảng trắng lộn xộn)"),
        Col("email", "TEXT", "Email as typed (may contain capitals and spaces)", "Email như được gõ (có thể có chữ hoa và khoảng trắng)"),
        Col("phone", "TEXT", "Phone in any format: spaces, dashes, dots, +84", "Số điện thoại đủ kiểu: khoảng trắng, gạch ngang, dấu chấm, +84"),
        Col("company_code", "TEXT", "COUNTRY-CITY-BRANCH, e.g. VN-HCM-0042 (city codes have 2 or 3 letters)", "QUỐC GIA-THÀNH PHỐ-CHI NHÁNH, vd. VN-HCM-0042 (mã thành phố có 2 hoặc 3 chữ)"),
        Col("amount_text", "TEXT", 'Deal size stored as text, e.g. "1,250.50 USD" (blank = unknown)', 'Giá trị deal lưu dạng chữ, vd. "1,250.50 USD" (trống = chưa biết)'),
        Col("tag1", "TEXT", "First tag (may be blank)", "Thẻ thứ nhất (có thể trống)"),
        Col("tag2", "TEXT", "Second tag (may be blank)", "Thẻ thứ hai (có thể trống)"),
        Col("tag3", "TEXT", "Third tag (may be blank)", "Thẻ thứ ba (có thể trống)"),
        Col("ref", "TEXT", "Tracking string key=value|key=value… (keys in any order)", "Chuỗi theo dõi key=value|key=value… (các key theo thứ tự bất kỳ)"),
        Col("notes", "TEXT", "Free text written by sales", "Ghi chú tự do của nhân viên bán hàng"),
    ],
    f"{N} leads in rows 2-{LAST} on every test",
    f"{N} lead ở dòng 2-{LAST} trên mọi test",
)

CONTEXT_EN = (
    "You are the Data Analyst of **LeadFlow**, a (fictional) B2B software company. Sales reps type leads into the CRM by hand, "
    "so the export is messy. Before any report, the data must be cleaned with formulas (the raw sheet stays untouched)."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **LeadFlow**, một công ty phần mềm B2B (hư cấu). Nhân viên bán hàng gõ lead vào CRM bằng tay, "
    "nên dữ liệu xuất ra rất lộn xộn. Trước mọi báo cáo, dữ liệu phải được làm sạch bằng công thức (sheet gốc giữ nguyên)."
)
LAYOUT_EN = "One answer row per lead, in the order of the `leads` sheet (Answer row 2 = `leads` row 2); `lead_id` is a reference to `leads!A2`, `leads!A3`…"
LAYOUT_VI = "Mỗi lead một dòng đáp án, theo thứ tự của sheet `leads` (dòng 2 của Answer = dòng 2 của `leads`); `lead_id` là tham chiếu tới `leads!A2`, `leads!A3`…"
LID = (Col("lead_id", "number", "`lead_id` of the same row of `leads`", "`lead_id` ở cùng dòng của `leads`"), "=leads!A{r}")
TEXT = {"width": 200}

# --- Excel text semantics in Python ----------------------------------------------------------------


def x_trim(s: str) -> str:
    """Excel TRIM: no leading/trailing spaces, single spaces inside."""
    return re.sub(r" +", " ", s.strip(" "))


def x_proper(s: str) -> str:
    """Excel PROPER: capital after every non-letter, lower case elsewhere."""
    out, prev_letter = [], False
    for ch in s:
        out.append(ch.lower() if prev_letter else ch.upper())
        prev_letter = ch.isalpha()
    return "".join(out)


def blank(v: object) -> bool:
    return v is None or (isinstance(v, float) and pd.isna(v)) or v == ""


# --- data ------------------------------------------------------------------------------------------


def messy_case(rng: random.Random, s: str) -> str:
    return rng.choice([s, s.lower(), s.upper(), s[0].lower() + s[1:].upper(), s])


def leads(rng: random.Random) -> list[dict[str, object]]:
    rows = []
    used: set[str] = set()
    first_id = rng.randrange(3000, 9000)
    for i in range(N):
        while True:
            fn, ln = rng.choice(FIRST), rng.choice(LASTN)
            if fn + ln not in used:
                used.add(fn + ln)
                break
        name = f"{messy_case(rng, fn)} {messy_case(rng, ln)}"
        email = f"{fn.lower()}.{ln.lower()}{rng.randint(1, 99)}@{rng.choice(DOMAINS)}"
        digits = "09" + "".join(str(rng.randint(0, 9)) for _ in range(8))
        phone = f"{digits[:4]} {digits[4:7]} {digits[7:]}"
        country, city = rng.choice(CODES)
        amount = round(rng.uniform(150, 950), 2)
        keys = [f"source={rng.choice(SOURCES)}", f"campaign={rng.choice(CAMPAIGNS)}", f"medium={rng.choice(MEDIUMS)}"]
        tags = rng.sample(TAGS, 3)
        rows.append(
            {
                "lead_id": first_id + i * 7,
                "full_name": name,
                "email": email,
                "phone": phone,
                "company_code": f"{country}-{city}-{rng.randint(1, 999):04d}",
                "amount_text": f"{amount:,.2f} USD",
                "tag1": tags[0],
                "tag2": tags[1] if rng.random() < 0.7 else None,
                "tag3": tags[2] if rng.random() < 0.5 else None,
                "ref": "|".join(keys),
                "notes": f"Paid order #{rng.randint(10000, 99999)} by card",
            }
        )
    return rows


def pick(rng: random.Random, rows: list[dict[str, object]], n: int) -> list[dict[str, object]]:
    return rng.sample(rows, n)


def b501(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    for r in pick(rng, t, 5):
        fn, ln = str(r["full_name"]).split(" ")
        r["full_name"] = rng.choice([f"{fn}  {ln}", f"  {fn}   {ln}", f"{fn}  {ln} "])
    if idx == 1:
        for r in pick(rng, t, 4):
            r["full_name"] = str(r["full_name"]).lower()
    if idx == 2:
        for r in pick(rng, t, 4):
            r["full_name"] = "  " + str(r["full_name"]).strip().lower()
    return {"leads": t}


def b502(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    if idx == 0:
        for r in pick(rng, t, 5):
            r["email"] = str(r["email"]).upper() if rng.random() < 0.5 else str(r["email"]).capitalize()
    if idx == 1:
        for r in pick(rng, t, 5):
            local, dom = str(r["email"]).split("@")
            r["email"] = rng.choice([f"{local} @{dom}", f"{local}@ {dom}", f"{local} @ {dom}"])
    return {"leads": t}


def b503(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    for r in t:
        d = re.sub(r"\D", "", str(r["phone"]))
        r["phone"] = {0: f"{d[:4]} {d[4:7]} {d[7:]}", 1: rng.choice([f"{d[:3]}.{d[3:6]}.{d[6:]}", f"{d[:4]}-{d[4:7]}-{d[7:]}", f"{d[:4]} {d[4:7]}.{d[7:]}"]), 2: rng.choice([f"{d[:4]} {d[4:7]} {d[7:]}", f"+84 {d[1:3]} {d[3:6]} {d[6:]}"])}[idx]
    if idx == 2:
        for r in pick(rng, t, 3):
            d = re.sub(r"\D", "", str(r["phone"]))[-9:]
            r["phone"] = f"+84 {d[:2]} {d[2:5]} {d[5:]}"
    return {"leads": t}


def b504(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    if idx == 1:
        for r in pick(rng, t, 4):
            r["company_code"] = f"VN-{rng.choice(['HN', 'DN'])}-{rng.randint(1, 999):04d}"
    return {"leads": t}


def b505(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    for r in t:
        keys = str(r["ref"]).split("|")
        if idx == 0:
            rng.shuffle(keys)
            if keys[0].startswith("source="):
                keys.append(keys.pop(0))
        elif idx == 1:
            src = [k for k in keys if k.startswith("source=")][0]
            others = [k for k in keys if k != src]
            rng.shuffle(others)
            keys = others + [src] if rng.random() < 0.6 else [src] + others
        else:
            camp = [k for k in keys if k.startswith("campaign=")][0]
            others = [k for k in keys if k != camp]
            keys = [others[0], camp, others[1]]
        r["ref"] = "|".join(keys)
    return {"leads": t}


def b506(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    if idx == 1:
        for r in pick(rng, t, 6):
            r["amount_text"] = f"{rng.uniform(1000, 25000):,.2f} USD"
    if idx == 2:
        for r in pick(rng, t, 3):
            r["amount_text"] = None
    return {"leads": t}


def b507(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    if idx == 1:
        for r in pick(rng, t, 4):
            r["tag2"], r["tag3"] = None, rng.choice(TAGS)
    if idx == 2:
        for r in pick(rng, t, 3):
            r["tag1"] = r["tag2"] = r["tag3"] = None
    return {"leads": t}


def b508(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    templates = ["Paid order #{n} by card", "#{n} refund requested", "Order #{n} - call back", "Upsell on #{n}"]
    for r in t:
        r["notes"] = rng.choice(templates).format(n=rng.randint(10000, 99999))
    if idx == 2:
        for r in pick(rng, t, 3):
            r["notes"] = rng.choice(["No order yet", "Call next week", "Sent brochure"])
    return {"leads": t}


def b509(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    # repeated emails (same lead entered twice): later copies take the email of an earlier row
    for k in rng.sample(range(3, N), 4):
        t[k]["email"] = t[rng.randrange(0, k)]["email"]
    if idx == 1:
        t[1]["email"] = t[0]["email"]
    return {"leads": t}


def b510(rng: random.Random, idx: int) -> Tables:
    t = leads(rng)
    for r in pick(rng, t, 4):
        fn, ln = str(r["full_name"]).split(" ")
        r["full_name"] = f"{fn}   {ln}"
    if idx == 1:
        for r in pick(rng, t, 5):
            r["email"] = str(r["email"]).upper()
    return {"leads": t}


# --- references ------------------------------------------------------------------------------------


def frame(f: dict[str, pd.DataFrame], **cols: list[object]) -> pd.DataFrame:
    return pd.DataFrame({"lead_id": f["leads"].lead_id, **cols})


def clean_phone(p: str) -> tuple[str, str]:
    d = p.replace(" ", "").replace("-", "").replace(".", "")
    return d, ("0" + d[3:] if d.startswith("+84") else d)


def utm(ref: str, key: str) -> str:
    return ref.split(key + "=", 1)[1].split("|", 1)[0]


def amount(v: object) -> float:
    return 0 if blank(v) else float(str(v).replace(" USD", "").replace(",", ""))


def tags(r) -> str:  # type: ignore[no-untyped-def]
    vals = [v for v in (r.tag1, r.tag2, r.tag3) if not blank(v)]
    return ", ".join(vals) if vals else "No tags"


def order_no(note: str) -> int:
    m = re.search(r"#(\d{5})", note)
    return int(m.group(1)) if m else 0


def occurrences(emails: list[str]) -> list[int]:
    seen: dict[str, int] = {}
    out = []
    for e in emails:
        k = e.lower()
        seen[k] = seen.get(k, 0) + 1
        out.append(seen[k])
    return out


# --- problems --------------------------------------------------------------------------------------

COMMON = {"sheets": [LEADS], "rows": ROWS, "layout_en": LAYOUT_EN, "layout_vi": LAYOUT_VI}
P = []

P.append(
    rowwise(
        **COMMON,
        slug="excel-501-clean-names",
        title="Clean Names",
        title_vi="Làm sạch họ tên",
        difficulty="easy",
        tags=["trim", "proper", "left", "find"],
        build=b501,
        cols=[
            LID,
            (Col("clean_name", "text", "Name with single spaces and Capitalised Words", "Tên có một khoảng trắng giữa các từ và Viết Hoa Chữ Đầu"), "=PROPER(TRIM(leads!B{r}))"),
            (Col("first_name", "text", "First word of clean_name", "Từ đầu tiên của clean_name"), '=LEFT(B{r},FIND(" ",B{r})-1)'),
        ],
        wrong={
            "no_trim": ("Does not TRIM -> double spaces inside the name stay", "Không TRIM -> khoảng trắng kép giữa tên vẫn còn", {"B": "=PROPER(leads!B{r})"}),
            "upper": ("Uses UPPER -> names are written with a capital first letter only (PROPER)", "Dùng UPPER -> tên chỉ viết hoa chữ cái đầu (PROPER)", {"B": "=UPPER(TRIM(leads!B{r}))"}),
            "first_from_raw": ("Takes the first name from the raw text -> leading spaces and lower case come back; use the clean name in B", "Lấy tên từ chữ gốc -> khoảng trắng đầu và chữ thường quay lại; hãy dùng tên đã làm sạch ở cột B", {"C": '=LEFT(leads!B{r},FIND(" ",leads!B{r})-1)'}),
        },
        reference=lambda f: frame(
            f,
            clean_name=[x_proper(x_trim(n)) for n in f["leads"].full_name],
            first_name=[x_proper(x_trim(n)).split(" ")[0] for n in f["leads"].full_name],
        ),
        formats={"B": TEXT, "C": {"width": 120}},
        context_en=CONTEXT_EN + " First job: names for the mailing tool.",
        context_vi=CONTEXT_VI + " Việc đầu tiên: họ tên cho công cụ gửi email.",
        rules=[
            ("`clean_name`: remove extra spaces with `TRIM` (also the double spaces **inside** the name).", "`clean_name`: bỏ khoảng trắng thừa bằng `TRIM` (cả khoảng trắng kép **bên trong** tên).", "no_trim"),
            ("Then `PROPER`: capital first letter, rest lower case (An Nguyen, not AN NGUYEN).", "Sau đó `PROPER`: viết hoa chữ đầu, còn lại chữ thường (An Nguyen, không phải AN NGUYEN).", "upper"),
            ('`first_name` = text before the first space **of `clean_name`** (column B): `LEFT(B2, FIND(" ", B2) - 1)`.', '`first_name` = phần trước khoảng trắng đầu tiên **của `clean_name`** (cột B): `LEFT(B2, FIND(" ", B2) - 1)`.', "first_from_raw"),
        ],
        approach_en=[
            "`TRIM` removes leading/trailing spaces and turns runs of spaces into one; `PROPER` capitalises each word: `=PROPER(TRIM(leads!B2))`.",
            '`FIND(" ", B2)` is the position of the first space; the first name is the `LEFT` part before it (hence `-1`).',
            "Build C on top of B (already clean), then fill both down to row 16.",
        ],
        approach_vi=[
            "`TRIM` bỏ khoảng trắng đầu/cuối và gộp nhiều khoảng trắng thành một; `PROPER` viết hoa chữ đầu mỗi từ: `=PROPER(TRIM(leads!B2))`.",
            '`FIND(" ", B2)` là vị trí khoảng trắng đầu tiên; tên là phần `LEFT` trước nó (vì vậy có `-1`).',
            "Xây cột C trên cột B (đã sạch), rồi kéo cả hai xuống dòng 16.",
        ],
        insight_en="PROPER turns 'McDonald' into 'Mcdonald'. Which names in your own data would PROPER damage?",
        insight_vi="PROPER biến 'McDonald' thành 'Mcdonald'. Những tên nào trong dữ liệu của bạn sẽ bị PROPER làm sai?",
        required_functions=["TRIM", "PROPER", "FIND"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-502-normalize-emails",
        title="Normalize Emails and Domains",
        title_vi="Chuẩn hóa email và tên miền",
        difficulty="easy",
        tags=["lower", "substitute", "textafter"],
        build=b502,
        cols=[
            LID,
            (Col("email_clean", "text", "Email in lower case without any space", "Email chữ thường, không có khoảng trắng"), '=LOWER(SUBSTITUTE(leads!C{r}," ",""))'),
            (Col("domain", "text", "Part of email_clean after @", "Phần sau @ của email_clean"), '=TEXTAFTER(B{r},"@")'),
        ],
        wrong={
            "no_lower": ("Does not lower-case -> emails are compared in lower case", "Không chuyển chữ thường -> email phải ở dạng chữ thường để so sánh", {"B": '=SUBSTITUTE(leads!C{r}," ","")'}),
            "trim_only": ("Uses TRIM -> TRIM keeps the space before or after @; every space must go (SUBSTITUTE)", "Dùng TRIM -> TRIM vẫn giữ khoảng trắng trước hoặc sau @; phải bỏ mọi khoảng trắng (SUBSTITUTE)", {"B": "=LOWER(TRIM(leads!C{r}))"}),
            "before_at": ("Uses TEXTBEFORE -> that is the user name; the domain is after @", "Dùng TEXTBEFORE -> đó là tên người dùng; tên miền nằm sau @", {"C": '=TEXTBEFORE(B{r},"@")'}),
        },
        reference=lambda f: frame(
            f,
            email_clean=[e.replace(" ", "").lower() for e in f["leads"].email],
            domain=[e.replace(" ", "").lower().split("@")[1] for e in f["leads"].email],
        ),
        formats={"B": TEXT, "C": {"width": 130}},
        context_en=CONTEXT_EN + " The email tool rejects addresses with capitals or spaces, and marketing wants to know which domains leads use.",
        context_vi=CONTEXT_VI + " Công cụ email từ chối địa chỉ có chữ hoa hoặc khoảng trắng, và marketing muốn biết lead dùng tên miền nào.",
        rules=[
            ("`email_clean` is in **lower case** (`LOWER`).", "`email_clean` ở dạng **chữ thường** (`LOWER`).", "no_lower"),
            ('Remove **every** space, also around the @: `SUBSTITUTE(text, " ", "")`.', 'Bỏ **mọi** khoảng trắng, kể cả quanh dấu @: `SUBSTITUTE(text, " ", "")`.', "trim_only"),
            ('`domain` = the part of `email_clean` **after** "@" (`TEXTAFTER`).', '`domain` = phần **sau** "@" của `email_clean` (`TEXTAFTER`).', "before_at"),
        ],
        approach_en=[
            '`SUBSTITUTE(text, old, new)` replaces every occurrence: `SUBSTITUTE(leads!C2," ","")` deletes all spaces.',
            '`=LOWER(SUBSTITUTE(leads!C2," ",""))` (the order does not matter here).',
            '`TEXTAFTER(B2,"@")` returns what follows the first @. Fill B2:C2 down.',
        ],
        approach_vi=[
            '`SUBSTITUTE(chuỗi, cũ, mới)` thay mọi lần xuất hiện: `SUBSTITUTE(leads!C2," ","")` xóa mọi khoảng trắng.',
            '`=LOWER(SUBSTITUTE(leads!C2," ",""))` (ở đây thứ tự không quan trọng).',
            '`TEXTAFTER(B2,"@")` trả về phần sau dấu @ đầu tiên. Kéo B2:C2 xuống.',
        ],
        insight_en="What share of leads use a free email (gmail, outlook) instead of a company domain? What does that say about lead quality?",
        insight_vi="Bao nhiêu phần trăm lead dùng email miễn phí (gmail, outlook) thay vì tên miền công ty? Điều đó nói gì về chất lượng lead?",
        required_functions=["LOWER", "SUBSTITUTE", "TEXTAFTER"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-503-standardize-phones",
        title="Standardize Phone Numbers",
        title_vi="Chuẩn hóa số điện thoại",
        difficulty="medium",
        tags=["substitute", "left", "mid"],
        build=b503,
        cols=[
            LID,
            (Col("digits", "text", "Phone without spaces, dashes and dots", "Số điện thoại không có khoảng trắng, gạch ngang và dấu chấm"), '=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D{r}," ",""),"-",""),".","")'),
            (Col("phone_local", "text", "digits with +84 replaced by 0", "digits với +84 thay bằng 0"), '=IF(LEFT(B{r},3)="+84","0"&MID(B{r},4,20),B{r})'),
        ],
        wrong={
            "keeps_spaces": ("Removes dashes and dots but not spaces", "Bỏ gạch ngang và dấu chấm nhưng không bỏ khoảng trắng", {"B": '=SUBSTITUTE(SUBSTITUTE(leads!D{r},"-",""),".","")'}),
            "keeps_dots": ("Removes spaces and dashes only -> phones typed with dots keep them", "Chỉ bỏ khoảng trắng và gạch ngang -> số gõ bằng dấu chấm vẫn còn dấu chấm", {"B": '=SUBSTITUTE(SUBSTITUTE(leads!D{r}," ",""),"-","")'}),
            "keeps_country_code": ("Keeps +84 -> local format starts with 0", "Giữ +84 -> định dạng nội địa bắt đầu bằng 0", {"C": "=B{r}"}),
        },
        reference=lambda f: frame(f, digits=[clean_phone(p)[0] for p in f["leads"].phone], phone_local=[clean_phone(p)[1] for p in f["leads"].phone]),
        formats={"B": {"width": 140}, "C": {"width": 140}},
        context_en=CONTEXT_EN + " The call-centre dialler needs one format: only digits, local numbers starting with 0.",
        context_vi=CONTEXT_VI + " Hệ thống gọi điện cần một định dạng duy nhất: chỉ chữ số, số nội địa bắt đầu bằng 0.",
        rules=[
            ('`digits`: remove the **spaces**.', '`digits`: bỏ các **khoảng trắng**.', "keeps_spaces"),
            ("Also remove the **dashes** and the **dots** (three nested `SUBSTITUTE`).", "Bỏ luôn **gạch ngang** và **dấu chấm** (ba `SUBSTITUTE` lồng nhau).", "keeps_dots"),
            ('`phone_local`: when `digits` starts with "+84", replace those 3 characters by "0".', '`phone_local`: khi `digits` bắt đầu bằng "+84", thay 3 ký tự đó bằng "0".', "keeps_country_code"),
        ],
        approach_en=[
            'Nest SUBSTITUTE: the inner one removes spaces, the next dashes, the outer dots: `=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D2," ",""),"-",""),".","")`.',
            '`LEFT(B2,3)="+84"` tests the prefix; `MID(B2,4,20)` is everything from the 4th character.',
            '`=IF(LEFT(B2,3)="+84","0"&MID(B2,4,20),B2)`; fill B2:C2 down.',
        ],
        approach_vi=[
            'Lồng SUBSTITUTE: lớp trong bỏ khoảng trắng, lớp kế bỏ gạch ngang, lớp ngoài bỏ dấu chấm: `=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D2," ",""),"-",""),".","")`.',
            '`LEFT(B2,3)="+84"` kiểm tra tiền tố; `MID(B2,4,20)` là mọi thứ từ ký tự thứ 4.',
            '`=IF(LEFT(B2,3)="+84","0"&MID(B2,4,20),B2)`; kéo B2:C2 xuống.',
        ],
        insight_en="Why must the cleaned phone stay text and not become a number? What happens to the leading 0?",
        insight_vi="Vì sao số điện thoại đã làm sạch phải giữ dạng chữ mà không đổi thành số? Số 0 ở đầu sẽ ra sao?",
        required_functions=["SUBSTITUTE"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-504-split-company-code",
        title="Split the Company Code",
        title_vi="Tách mã công ty",
        difficulty="medium",
        tags=["textbefore", "textafter", "value"],
        build=b504,
        cols=[
            LID,
            (Col("country", "text", "Text before the first dash", "Phần trước dấu gạch đầu tiên"), '=TEXTBEFORE(leads!E{r},"-")'),
            (Col("city", "text", "Text between the two dashes", "Phần giữa hai dấu gạch"), '=TEXTBEFORE(TEXTAFTER(leads!E{r},"-"),"-")'),
            (Col("branch_no", "number", "Last part as a number (0042 -> 42)", "Phần cuối dạng số (0042 -> 42)"), '=VALUE(TEXTAFTER(leads!E{r},"-",-1))'),
        ],
        wrong={
            "left_three": ("Takes LEFT(code,3) -> that includes the dash (VN-)", "Lấy LEFT(code,3) -> bao gồm cả dấu gạch (VN-)", {"B": "=LEFT(leads!E{r},3)"}),
            "fixed_mid": ("Takes MID(code,4,3) -> city codes have 2 or 3 letters, HN becomes HN-", "Lấy MID(code,4,3) -> mã thành phố có 2 hoặc 3 chữ, HN thành HN-", {"C": "=MID(leads!E{r},4,3)"}),
            "branch_as_text": ('Keeps the branch as text ("0042") -> convert it with VALUE', 'Giữ chi nhánh dạng chữ ("0042") -> đổi bằng VALUE', {"D": '=TEXTAFTER(leads!E{r},"-",-1)'}),
        },
        reference=lambda f: frame(
            f,
            country=[c.split("-")[0] for c in f["leads"].company_code],
            city=[c.split("-")[1] for c in f["leads"].company_code],
            branch_no=[int(c.split("-")[2]) for c in f["leads"].company_code],
        ),
        context_en=CONTEXT_EN + " The company code packs three fields: COUNTRY-CITY-BRANCH. Territory planning needs them in separate columns.",
        context_vi=CONTEXT_VI + " Mã công ty gói ba trường: QUỐC GIA-THÀNH PHỐ-CHI NHÁNH. Kế hoạch phân vùng cần chúng ở các cột riêng.",
        rules=[
            ('`country` = text **before** the first "-" (`TEXTBEFORE`), without the dash.', '`country` = phần **trước** dấu "-" đầu tiên (`TEXTBEFORE`), không kèm dấu gạch.', "left_three"),
            ("`city` = text **between** the dashes: its length varies (HN, HCM), so do not count characters.", "`city` = phần **giữa** hai dấu gạch: độ dài thay đổi (HN, HCM), nên đừng đếm ký tự.", "fixed_mid"),
            ('`branch_no` = last part converted to a **number** with `VALUE` (0042 -> 42).', '`branch_no` = phần cuối được đổi thành **số** bằng `VALUE` (0042 -> 42).', "branch_as_text"),
        ],
        approach_en=[
            '`TEXTBEFORE(text,"-")` = before the first dash; `TEXTAFTER(text,"-")` = after it.',
            'Middle part: `TEXTBEFORE(TEXTAFTER(leads!E2,"-"),"-")`. Last part: `TEXTAFTER(leads!E2,"-",-1)` (-1 = last dash).',
            "Text functions always return text: wrap the branch in `VALUE` to get a number. Fill B2:D2 down.",
        ],
        approach_vi=[
            '`TEXTBEFORE(chuỗi,"-")` = phần trước dấu gạch đầu tiên; `TEXTAFTER(chuỗi,"-")` = phần sau nó.',
            'Phần giữa: `TEXTBEFORE(TEXTAFTER(leads!E2,"-"),"-")`. Phần cuối: `TEXTAFTER(leads!E2,"-",-1)` (-1 = dấu gạch cuối).',
            "Hàm văn bản luôn trả về chữ: bọc chi nhánh trong `VALUE` để có số. Kéo B2:D2 xuống.",
        ],
        insight_en="How many leads per country and city? Which territory looks under-served?",
        insight_vi="Mỗi quốc gia và thành phố có bao nhiêu lead? Vùng nào có vẻ chưa được khai thác?",
        required_functions=["TEXTBEFORE", "TEXTAFTER", "VALUE"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-505-parse-tracking-string",
        title="Parse the Tracking String",
        title_vi="Tách chuỗi mã vận chuyển",
        difficulty="hard",
        tags=["textafter", "textbefore", "parsing"],
        build=b505,
        cols=[
            LID,
            (Col("source", "text", "Value of the source key", "Giá trị của key source"), '=TEXTBEFORE(TEXTAFTER(leads!J{r},"source=")&"|","|")'),
            (Col("campaign", "text", "Value of the campaign key", "Giá trị của key campaign"), '=TEXTBEFORE(TEXTAFTER(leads!J{r},"campaign=")&"|","|")'),
        ],
        wrong={
            "first_value": ('Takes the text after the first "=" -> keys come in any order, search for "source=" itself', 'Lấy phần sau dấu "=" đầu tiên -> các key theo thứ tự bất kỳ, phải tìm chính "source="', {"B": '=TEXTBEFORE(TEXTAFTER(leads!J{r},"=")&"|","|")'}),
            "no_end_marker": ('Does not add "|" before TEXTBEFORE -> when source is the last key there is no "|" after it and the result is #N/A', 'Không thêm "|" trước TEXTBEFORE -> khi source là key cuối thì sau nó không có "|" và kết quả là #N/A', {"B": '=TEXTBEFORE(TEXTAFTER(leads!J{r},"source="),"|")'}),
            "campaign_tail": ('Stops after TEXTAFTER for the campaign -> the following keys ("|medium=…") stay attached', 'Chỉ dùng TEXTAFTER cho campaign -> các key phía sau ("|medium=…") vẫn dính theo', {"C": '=TEXTAFTER(leads!J{r},"campaign=")'}),
        },
        reference=lambda f: frame(f, source=[utm(x, "source") for x in f["leads"].ref], campaign=[utm(x, "campaign") for x in f["leads"].ref]),
        formats={"B": {"width": 120}, "C": {"width": 120}},
        context_en=CONTEXT_EN + ' Each lead carries a tracking string such as `campaign=launch|source=google|medium=cpc`. Marketing wants the source and the campaign.',
        context_vi=CONTEXT_VI + ' Mỗi lead có một chuỗi theo dõi như `campaign=launch|source=google|medium=cpc`. Marketing muốn lấy source và campaign.',
        rules=[
            ('`source` = the text after **"source="** (the keys are in any order).', '`source` = phần sau **"source="** (các key theo thứ tự bất kỳ).', "first_value"),
            ('It stops at the next "|"; when the key is the last one there is none, so append "|" first: `TEXTBEFORE(TEXTAFTER(…)&"|","|")`.', 'Nó dừng ở dấu "|" kế tiếp; khi key nằm cuối thì không có dấu đó, nên nối thêm "|" trước: `TEXTBEFORE(TEXTAFTER(…)&"|","|")`.', "no_end_marker"),
            ('`campaign`: same pattern with "campaign=" (cut at the next "|").', '`campaign`: cùng cách với "campaign=" (cắt ở dấu "|" kế tiếp).', "campaign_tail"),
        ],
        approach_en=[
            '`TEXTAFTER(leads!J2,"source=")` starts right after the key, wherever it is.',
            'The value ends at the next "|". Appending "|" guarantees there is one: `TEXTAFTER(…)&"|"`.',
            '`=TEXTBEFORE(TEXTAFTER(leads!J2,"source=")&"|","|")`; same for campaign; fill down.',
        ],
        approach_vi=[
            '`TEXTAFTER(leads!J2,"source=")` bắt đầu ngay sau key, dù key nằm ở đâu.',
            'Giá trị kết thúc ở dấu "|" kế tiếp. Nối thêm "|" để chắc chắn luôn có một dấu: `TEXTAFTER(…)&"|"`.',
            '`=TEXTBEFORE(TEXTAFTER(leads!J2,"source=")&"|","|")`; làm tương tự cho campaign; kéo xuống.',
        ],
        insight_en="Which source brings the most leads? Is it also the one with the biggest deals?",
        insight_vi="Nguồn nào mang về nhiều lead nhất? Đó có phải nguồn có deal lớn nhất không?",
        required_functions=["TEXTAFTER", "TEXTBEFORE"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-506-amounts-stored-as-text",
        title="Amounts Stored as Text",
        title_vi="Số tiền bị lưu dạng chữ",
        difficulty="medium",
        tags=["value", "substitute", "text-to-number"],
        build=b506,
        cols=[
            LID,
            (Col("amount", "number", "Deal size as a number; 0 when blank", "Giá trị deal dạng số; 0 khi trống"), '=IF(leads!F{r}="",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F{r}," USD",""),",","")))'),
        ],
        wrong={
            "text_result": ("Removes the text but does not convert -> the result is still text, SUM ignores it", "Bỏ chữ nhưng không chuyển đổi -> kết quả vẫn là chữ, SUM bỏ qua nó", {"B": '=IF(leads!F{r}="",0,SUBSTITUTE(SUBSTITUTE(leads!F{r}," USD",""),",",""))'}),
            "keeps_unit": ('Keeps " USD" -> VALUE cannot read a number followed by a unit (#VALUE!)', 'Giữ " USD" -> VALUE không đọc được số có đơn vị phía sau (#VALUE!)', {"B": '=IF(leads!F{r}="",0,VALUE(SUBSTITUTE(leads!F{r},",","")))'}),
            "blank_error": ("Does not handle blanks -> VALUE of an empty text is an error; unknown amounts are 0", "Không xử lý ô trống -> VALUE của chuỗi rỗng bị lỗi; giá trị chưa biết là 0", {"B": '=VALUE(SUBSTITUTE(SUBSTITUTE(leads!F{r}," USD",""),",",""))'}),
        },
        reference=lambda f: frame(f, amount=[amount(v) for v in f["leads"].amount_text]),
        formats={"B": {"format": "number", "decimals": 2}},
        context_en=CONTEXT_EN + ' The deal size was exported as text ("1,250.50 USD"), so SUM returns 0. Convert it into numbers.',
        context_vi=CONTEXT_VI + ' Giá trị deal bị xuất ra dạng chữ ("1,250.50 USD") nên SUM trả về 0. Hãy đổi chúng thành số.',
        rules=[
            ("The result must be a **number** (`VALUE`), not a text that looks like a number.", "Kết quả phải là **số** (`VALUE`), không phải chữ trông giống số.", "text_result"),
            ('Remove the unit " USD" (and the thousands separator ",") before `VALUE`: VALUE only reads a plain number.', 'Bỏ đơn vị " USD" (và dấu phân cách hàng nghìn ",") trước khi `VALUE`: VALUE chỉ đọc được một con số trơn.', "keeps_unit"),
            ("A blank amount gives **0** (test the blank first).", "Giá trị trống cho kết quả **0** (kiểm tra ô trống trước).", "blank_error"),
        ],
        approach_en=[
            'Strip the unit and the separator: `SUBSTITUTE(SUBSTITUTE(leads!F2," USD",""),",","")` -> "1250.50" (still text).',
            "`VALUE(…)` converts that text into the number 1250.5.",
            '`=IF(leads!F2="",0,VALUE(…))`, filled down. Check with `=SUM(B2:B16)` that it now adds up.',
        ],
        approach_vi=[
            'Bỏ đơn vị và dấu phân cách: `SUBSTITUTE(SUBSTITUTE(leads!F2," USD",""),",","")` -> "1250.50" (vẫn là chữ).',
            "`VALUE(…)` đổi chuỗi đó thành số 1250.5.",
            '`=IF(leads!F2="",0,VALUE(…))`, rồi kéo xuống. Kiểm tra bằng `=SUM(B2:B16)` xem giờ đã cộng được chưa.',
        ],
        insight_en="Should an unknown amount be 0 or blank in a pipeline report? What does each choice do to the average deal size?",
        insight_vi="Trong báo cáo pipeline, giá trị chưa biết nên là 0 hay để trống? Mỗi cách ảnh hưởng thế nào tới giá trị deal trung bình?",
        required_functions=["VALUE", "SUBSTITUTE"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-507-join-tags",
        title="Join Tags into One Cell",
        title_vi="Gộp các thẻ vào một ô",
        difficulty="easy",
        tags=["textjoin", "counta"],
        build=b507,
        cols=[
            LID,
            (Col("tags", "text", 'tag1, tag2, tag3 joined with ", " (blanks skipped); "No tags" if none', 'tag1, tag2, tag3 nối bằng ", " (bỏ ô trống); "No tags" nếu không có'), '=IF(COUNTA(leads!G{r}:I{r})=0,"No tags",TEXTJOIN(", ",TRUE,leads!G{r}:I{r}))'),
        ],
        wrong={
            "no_delimiter": ("Uses CONCAT -> the tags are glued together (vipb2b); separate them with ', '", "Dùng CONCAT -> các thẻ dính liền nhau (vipb2b); phải ngăn cách bằng ', '", {"B": '=IF(COUNTA(leads!G{r}:I{r})=0,"No tags",CONCAT(leads!G{r}:I{r}))'}),
            "keeps_empty": ('Uses FALSE in TEXTJOIN -> a blank tag leaves ", ," in the text', 'Dùng FALSE trong TEXTJOIN -> thẻ trống để lại ", ," trong chuỗi', {"B": '=IF(COUNTA(leads!G{r}:I{r})=0,"No tags",TEXTJOIN(", ",FALSE,leads!G{r}:I{r}))'}),
            "no_fallback": ('Does not handle leads without tags -> they must show "No tags", not an empty cell', 'Không xử lý lead không có thẻ -> phải hiện "No tags", không phải ô trống', {"B": '=TEXTJOIN(", ",TRUE,leads!G{r}:I{r})'}),
        },
        reference=lambda f: frame(f, tags=[tags(r) for r in f["leads"].itertuples(index=False)]),
        formats={"B": TEXT},
        context_en=CONTEXT_EN + " The newsletter tool imports tags as one comma-separated field.",
        context_vi=CONTEXT_VI + " Công cụ gửi bản tin nhập thẻ dưới dạng một trường ngăn cách bằng dấu phẩy.",
        rules=[
            ('Join `tag1`, `tag2`, `tag3` with the delimiter **", "** (comma + space).', 'Nối `tag1`, `tag2`, `tag3` bằng dấu phân cách **", "** (phẩy + khoảng trắng).', "no_delimiter"),
            ("Skip blank tags: no `, ,` and no comma at the end (`TEXTJOIN(…, TRUE, …)`).", "Bỏ qua thẻ trống: không có `, ,` và không có dấu phẩy ở cuối (`TEXTJOIN(…, TRUE, …)`).", "keeps_empty"),
            ('A lead with no tag at all shows `"No tags"`.', 'Lead không có thẻ nào hiện `"No tags"`.', "no_fallback"),
        ],
        approach_en=[
            '`TEXTJOIN(delimiter, ignore_empty, range)` joins a range: `TEXTJOIN(", ",TRUE,leads!G2:I2)`.',
            '`COUNTA(leads!G2:I2)=0` is TRUE when the three tags are blank.',
            '`=IF(COUNTA(leads!G2:I2)=0,"No tags",TEXTJOIN(", ",TRUE,leads!G2:I2))`, filled down.',
        ],
        approach_vi=[
            '`TEXTJOIN(dấu_phân_cách, bỏ_trống, vùng)` nối một vùng: `TEXTJOIN(", ",TRUE,leads!G2:I2)`.',
            '`COUNTA(leads!G2:I2)=0` là TRUE khi cả ba thẻ đều trống.',
            '`=IF(COUNTA(leads!G2:I2)=0,"No tags",TEXTJOIN(", ",TRUE,leads!G2:I2))`, rồi kéo xuống.',
        ],
        insight_en="Joined tags are easy to read but hard to count. How would you count leads tagged 'vip' from the joined column?",
        insight_vi="Thẻ đã gộp dễ đọc nhưng khó đếm. Bạn sẽ đếm số lead có thẻ 'vip' từ cột đã gộp như thế nào?",
        required_functions=["TEXTJOIN"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-508-extract-order-number",
        title="Extract the Order Number from Notes",
        title_vi="Trích số đơn hàng từ ghi chú",
        difficulty="medium",
        tags=["mid", "find", "value", "iferror"],
        build=b508,
        cols=[
            LID,
            (Col("order_no", "number", "The 5 digits after #, as a number; 0 if there is no #", "5 chữ số sau dấu #, dạng số; 0 nếu không có #"), '=IFERROR(VALUE(MID(leads!K{r},FIND("#",leads!K{r})+1,5)),0)'),
        ],
        wrong={
            "includes_hash": ('Starts at FIND("#") instead of FIND("#")+1 -> the # is included and VALUE fails', 'Bắt đầu tại FIND("#") thay vì FIND("#")+1 -> dấu # bị lấy kèm và VALUE bị lỗi', {"B": '=IFERROR(VALUE(MID(leads!K{r},FIND("#",leads!K{r}),5)),0)'}),
            "text_result": ('Keeps the digits as text -> order numbers are matched as numbers', 'Giữ các chữ số dạng chữ -> số đơn được so khớp dạng số', {"B": '=IFERROR(MID(leads!K{r},FIND("#",leads!K{r})+1,5),0)'}),
            "no_iferror": ("Does not catch notes without # -> FIND returns #VALUE!; show 0", "Không bắt ghi chú không có # -> FIND trả về #VALUE!; phải hiện 0", {"B": '=VALUE(MID(leads!K{r},FIND("#",leads!K{r})+1,5))'}),
        },
        reference=lambda f: frame(f, order_no=[order_no(n) for n in f["leads"].notes]),
        context_en=CONTEXT_EN + ' Sales write the order number in the notes after a "#" (always 5 digits), anywhere in the text.',
        context_vi=CONTEXT_VI + ' Nhân viên bán hàng ghi số đơn trong phần ghi chú sau dấu "#" (luôn 5 chữ số), ở vị trí bất kỳ.',
        rules=[
            ('The order number starts **right after** "#": `MID(text, FIND("#", text) + 1, 5)`.', 'Số đơn bắt đầu **ngay sau** "#": `MID(text, FIND("#", text) + 1, 5)`.', "includes_hash"),
            ("Return it as a **number** (`VALUE`).", "Trả về dạng **số** (`VALUE`).", "text_result"),
            ('A note without "#" gives **0** (`IFERROR`).', 'Ghi chú không có "#" cho kết quả **0** (`IFERROR`).', "no_iferror"),
        ],
        approach_en=[
            '`FIND("#", leads!K2)` = position of the #, wherever it is in the note.',
            "`MID(text, start, 5)` takes 5 characters from start = that position + 1; `VALUE` turns them into a number.",
            '`=IFERROR(VALUE(MID(leads!K2,FIND("#",leads!K2)+1,5)),0)`, filled down.',
        ],
        approach_vi=[
            '`FIND("#", leads!K2)` = vị trí dấu #, dù nó nằm ở đâu trong ghi chú.',
            "`MID(chuỗi, vị_trí, 5)` lấy 5 ký tự từ vị trí = vị trí đó + 1; `VALUE` đổi chúng thành số.",
            '`=IFERROR(VALUE(MID(leads!K2,FIND("#",leads!K2)+1,5)),0)`, rồi kéo xuống.',
        ],
        insight_en="Free-text notes are fragile. What rule would you propose to the sales team so this column is never needed again?",
        insight_vi="Ghi chú tự do rất dễ sai. Bạn sẽ đề xuất quy tắc gì cho đội bán hàng để không bao giờ cần cột này nữa?",
        required_functions=["MID", "FIND", "VALUE"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-509-flag-duplicate-leads",
        title="Flag Duplicate Leads",
        title_vi="Đánh dấu lead bị trùng",
        difficulty="medium",
        tags=["countif", "expanding-range", "deduplication"],
        build=b509,
        cols=[
            LID,
            (Col("occurrence", "number", "How many times the email has appeared so far (this row included)", "Email đã xuất hiện bao nhiêu lần tính tới dòng này (kể cả dòng này)"), "=COUNTIF(leads!$C$2:C{r},leads!C{r})"),
            (Col("status", "text", '"Duplicate" from the 2nd occurrence, else "Unique"', '"Duplicate" từ lần xuất hiện thứ 2, ngược lại "Unique"'), '=IF(B{r}>1,"Duplicate","Unique")'),
        ],
        wrong={
            "whole_column": ("Counts in the whole column -> the FIRST entry of a repeated email is also counted 2; count only rows up to the current one", "Đếm trên cả cột -> lần nhập ĐẦU TIÊN của email lặp cũng bị đếm 2; chỉ đếm các dòng tới dòng hiện tại", {"B": f"=COUNTIF(leads!$C$2:$C${LAST},leads!C{{r}})"}),
            "start_not_anchored": ("Writes C2:C2 without $ -> filled down the range becomes C3:C3, C4:C4… and only counts itself", "Viết C2:C2 không có $ -> kéo xuống vùng thành C3:C3, C4:C4… và chỉ đếm chính nó", {"B": "=COUNTIF(leads!C{r}:C{r},leads!C{r})"}),
            "ge_one": ('Uses >= 1 -> every row has at least 1 occurrence, so every lead looks like a duplicate', 'Dùng >= 1 -> dòng nào cũng xuất hiện ít nhất 1 lần nên lead nào cũng thành trùng', {"C": '=IF(B{r}>=1,"Duplicate","Unique")'}),
        },
        reference=lambda f: (
            lambda occ: frame(f, occurrence=occ, status=["Duplicate" if o > 1 else "Unique" for o in occ])
        )(occurrences(list(f["leads"].email))),
        context_en=CONTEXT_EN + " Some leads were entered twice. The first entry stays, later copies must be flagged.",
        context_vi=CONTEXT_VI + " Một số lead bị nhập hai lần. Lần nhập đầu được giữ, các bản sao sau phải được đánh dấu.",
        rules=[
            ("`occurrence` counts the email from row 2 **down to the current row only** (expanding range), so the first entry gets 1.", "`occurrence` đếm email từ dòng 2 **tới dòng hiện tại thôi** (vùng mở rộng dần), nên lần nhập đầu được 1.", "whole_column"),
            ("The start of the range is fixed, the end moves: `leads!$C$2:C2`.", "Điểm đầu của vùng cố định, điểm cuối di chuyển: `leads!$C$2:C2`.", "start_not_anchored"),
            ('`status` = "Duplicate" when `occurrence` is **greater than 1**, else "Unique".', '`status` = "Duplicate" khi `occurrence` **lớn hơn 1**, ngược lại "Unique".', "ge_one"),
        ],
        approach_en=[
            "`COUNTIF(range, value)` counts matching cells (not case-sensitive).",
            "An **expanding range** `leads!$C$2:C2` grows by one row each time you fill down: row 5 counts C2:C5.",
            '`=COUNTIF(leads!$C$2:C2,leads!C2)` then `=IF(B2>1,"Duplicate","Unique")`; fill down to row 16.',
        ],
        approach_vi=[
            "`COUNTIF(vùng, giá_trị)` đếm các ô khớp (không phân biệt hoa thường).",
            "**Vùng mở rộng** `leads!$C$2:C2` dài thêm một dòng mỗi lần kéo xuống: dòng 5 đếm C2:C5.",
            '`=COUNTIF(leads!$C$2:C2,leads!C2)` rồi `=IF(B2>1,"Duplicate","Unique")`; kéo xuống dòng 16.',
        ],
        insight_en="Duplicates inflate the lead count. By how much would this month's 'new leads' KPI drop after removing them?",
        insight_vi="Bản trùng làm phồng số lượng lead. Chỉ số 'lead mới' của tháng này sẽ giảm bao nhiêu sau khi loại chúng?",
        required_functions=["COUNTIF"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-510-contact-card",
        title="Build a Clean Contact Line",
        title_vi="Tạo dòng thông tin liên hệ sạch",
        difficulty="medium",
        tags=["trim", "proper", "lower", "concatenation"],
        build=b510,
        cols=[
            LID,
            (Col("contact", "text", 'Clean name, a space, then the clean email between < >', 'Tên đã làm sạch, một khoảng trắng, rồi email đã làm sạch trong < >'), '=PROPER(TRIM(leads!B{r}))&" <"&LOWER(SUBSTITUTE(leads!C{r}," ",""))&">"'),
        ],
        wrong={
            "no_trim": ("Does not TRIM the name -> double spaces inside the name stay", "Không TRIM tên -> khoảng trắng kép bên trong tên vẫn còn", {"B": '=PROPER(leads!B{r})&" <"&LOWER(SUBSTITUTE(leads!C{r}," ",""))&">"'}),
            "email_not_lower": ("Does not lower-case the email", "Không chuyển email sang chữ thường", {"B": '=PROPER(TRIM(leads!B{r}))&" <"&SUBSTITUTE(leads!C{r}," ","")&">"'}),
            "no_space": ('Joins without the space -> the format is "Name <email>" with a space before <', 'Nối không có khoảng trắng -> định dạng là "Tên <email>" có khoảng trắng trước <', {"B": '=PROPER(TRIM(leads!B{r}))&"<"&LOWER(SUBSTITUTE(leads!C{r}," ",""))&">"'}),
        },
        reference=lambda f: frame(f, contact=[f"{x_proper(x_trim(n))} <{e.replace(' ', '').lower()}>" for n, e in zip(f["leads"].full_name, f["leads"].email, strict=True)]),
        formats={"B": {"width": 300}},
        context_en=CONTEXT_EN + ' The email client imports contacts as one line: `An Nguyen <an.nguyen12@acme.vn>`.',
        context_vi=CONTEXT_VI + ' Ứng dụng email nhập liên hệ dưới dạng một dòng: `An Nguyen <an.nguyen12@acme.vn>`.',
        rules=[
            ("The name is `PROPER(TRIM(full_name))`: single spaces inside.", "Tên là `PROPER(TRIM(full_name))`: một khoảng trắng giữa các từ.", "no_trim"),
            ("The email is in lower case without spaces.", "Email ở dạng chữ thường, không có khoảng trắng.", "email_not_lower"),
            ('Exact format: name, **one space**, `<`, email, `>` (join with `&`).', 'Định dạng chính xác: tên, **một khoảng trắng**, `<`, email, `>` (nối bằng `&`).', "no_space"),
        ],
        approach_en=[
            "`&` joins texts: `\"a\"&\"b\"` = \"ab\". Spaces and brackets are texts too.",
            'Clean each part: `PROPER(TRIM(leads!B2))` and `LOWER(SUBSTITUTE(leads!C2," ",""))`.',
            '`=PROPER(TRIM(leads!B2))&" <"&LOWER(SUBSTITUTE(leads!C2," ",""))&">"`, filled down.',
        ],
        approach_vi=[
            "`&` nối chuỗi: `\"a\"&\"b\"` = \"ab\". Khoảng trắng và dấu ngoặc cũng là chuỗi.",
            'Làm sạch từng phần: `PROPER(TRIM(leads!B2))` và `LOWER(SUBSTITUTE(leads!C2," ",""))`.',
            '`=PROPER(TRIM(leads!B2))&" <"&LOWER(SUBSTITUTE(leads!C2," ",""))&">"`, rồi kéo xuống.',
        ],
        insight_en="Which cleaning step changed the most rows here? Where in the data-entry process should that be fixed?",
        insight_vi="Bước làm sạch nào thay đổi nhiều dòng nhất ở đây? Nên sửa ở khâu nào của quá trình nhập liệu?",
        required_functions=["PROPER", "TRIM", "LOWER"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
