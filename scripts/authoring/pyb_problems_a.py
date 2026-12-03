# scripts/authoring/pyb_problems_a.py
"""Python for Beginner, topics 1-4 (python-71n .. python-74n): basics, strings, conditions, loops."""

from __future__ import annotations

import numpy as np

from pyfunc_authoring import Arg, P, Wrong, code

T1, T2, T3, T4 = "pyb-basics", "pyb-strings", "pyb-conditions", "pyb-loops"


def ri(rng: np.random.Generator, lo: int, hi: int) -> int:
    return int(rng.integers(lo, hi + 1))


def pick(rng: np.random.Generator, items: list) -> object:
    return items[int(rng.integers(0, len(items)))]


def scalar(name: str, sql: str, en: str, vi: str) -> Arg:
    return Arg(name, "scalar", [(name, sql, en, vi)])


def singular(name: str) -> str:
    if name.endswith("ies"):
        return name[:-3] + "y"
    return name[:-1] if name.endswith("s") else name


def lst(name: str, sql: str, en: str, vi: str) -> Arg:
    return Arg(name, "list", [(singular(name), sql, en, vi)])


# ============================================================ Topic 1: basics (BeanBox coffee)

def _price_qty(rng, test):
    return {"price": [(ri(rng, 25, 65) * 1000,)], "qty": [(ri(rng, 1, 9),)]}


P711 = P(
    "711", "order-total", "Order Total", "Tổng tiền một đơn hàng", "easy", "F", "order_total",
    [scalar("price", "INTEGER", "price of one cup (VND)", "giá một ly (VND)"),
     scalar("qty", "INTEGER", "number of cups", "số ly")],
    _price_qty,
    "BeanBox coffee sells drinks by the cup. Complete the function that returns how much a customer pays.",
    "Quán cà phê BeanBox bán theo ly. Hoàn thành hàm trả về số tiền khách phải trả.",
    ["Total = price × quantity.", "Return a number (int), not text."],
    ["Tổng tiền = giá × số lượng.", "Trả về số (int), không phải chuỗi."],
    "An `int`: the amount to pay.", "Một số `int`: số tiền phải trả.",
    code("""
        def order_total(price, qty):
            total = price * qty
            return total
    """),
    [Wrong("returns_text", "returns the total as text (str(total)): '155000' is not 155000",
           "trả về tổng dưới dạng chuỗi (str(total)): '155000' khác 155000",
           code("""
               def order_total(price, qty):
                   total = price * qty
                   return str(total)
           """)),
     Wrong("adds", "adds price and quantity instead of multiplying", "cộng giá với số lượng thay vì nhân",
           code("""
               def order_total(price, qty):
                   total = price + qty
                   return total
           """))],
    ["Multiply the two arguments with `*`.", "Return the result with `return`."],
    ["Nhân hai đối số bằng `*`.", "Trả kết quả bằng `return`."],
    tags=["variables", "arithmetic"],
    starter=code("""
        def order_total(price, qty):
            total = ___ * ___
            return ___
    """),
)


def _amount(rng, test):
    return {"amount": [(ri(rng, 30_001, 899_999),)]}


P712 = P(
    "712", "add-vat", "Add 8% VAT", "Cộng thuế VAT 8%", "easy", "F", "add_vat",
    [scalar("amount", "INTEGER", "bill before VAT (VND)", "hóa đơn trước VAT (VND)")],
    _amount,
    "The bill is shown before VAT. Complete the function that adds 8% VAT and rounds to whole đồng.",
    "Hóa đơn đang là số trước VAT. Hoàn thành hàm cộng 8% VAT và làm tròn đến đồng.",
    ["Bill with VAT = amount × 1.08.", "Round the **final** result to 0 decimals with `round()`."],
    ["Tiền sau VAT = amount × 1.08.", "Làm tròn **kết quả cuối** về 0 chữ số thập phân bằng `round()`."],
    "An `int`: the bill with VAT.", "Một số `int`: hóa đơn đã cộng VAT.",
    code("""
        def add_vat(amount):
            with_vat = amount * 1.08
            return round(with_vat)
    """),
    [Wrong("no_round", "forgets to round: returns 37800.54 instead of 37801", "quên làm tròn: trả về 37800.54 thay vì 37801",
           code("""
               def add_vat(amount):
                   with_vat = amount * 1.08
                   return with_vat
           """)),
     Wrong("vat_only", "returns only the VAT (amount × 0.08), not the bill with VAT",
           "chỉ trả về tiền thuế (amount × 0.08), không phải hóa đơn sau VAT",
           code("""
               def add_vat(amount):
                   return round(amount * 0.08)
           """))],
    ["Multiply by 1.08 (100% of the bill + 8% tax).", "Round the result with `round(x)`."],
    ["Nhân với 1.08 (100% hóa đơn + 8% thuế).", "Làm tròn kết quả bằng `round(x)`."],
    tags=["arithmetic", "round"],
    starter=code("""
        def add_vat(amount):
            with_vat = amount * ___
            return ___(with_vat)
    """),
)


def _discount(rng, test):
    return {"price": [(ri(rng, 40, 400) * 1000,)], "pct": [(pick(rng, [5, 10, 15, 20, 25, 30]),)]}


P713 = P(
    "713", "fix-the-discount", "Fix the Discount Calculation", "Sửa lỗi tính giảm giá", "easy", "B", "price_after_discount",
    [scalar("price", "INTEGER", "list price (VND)", "giá niêm yết (VND)"),
     scalar("pct", "INTEGER", "discount in percent, e.g. 15", "phần trăm giảm, ví dụ 15")],
    _discount,
    "A loyalty discount of `pct` percent is applied to the list price, but the code returns strange numbers.",
    "Khách thân thiết được giảm `pct` phần trăm trên giá niêm yết, nhưng code trả về các con số lạ.",
    ["Price after discount = price × (1 − pct / 100).", "Round to whole đồng with `round()`."],
    ["Giá sau giảm = price × (1 − pct / 100).", "Làm tròn đến đồng bằng `round()`."],
    "An `int`: the discounted price.", "Một số `int`: giá sau giảm.",
    code("""
        def price_after_discount(price, pct):
            return round(price * (1 - pct / 100))
    """),
    [Wrong("precedence", "operator precedence: price * 1 - pct / 100 subtracts a tiny number instead of a percentage",
           "thứ tự ưu tiên phép toán: price * 1 - pct / 100 chỉ trừ đi một số rất nhỏ thay vì phần trăm",
           code("""
               def price_after_discount(price, pct):
                   return round(price * 1 - pct / 100)
           """)),
     Wrong("subtract_pct", "subtracts the percentage as đồng (price - pct)", "trừ thẳng số phần trăm như tiền (price - pct)",
           code("""
               def price_after_discount(price, pct):
                   return round(price - pct)
           """))],
    ["`*` and `/` run before `-`: put `1 - pct / 100` in parentheses.", "Then multiply and round."],
    ["`*` và `/` được tính trước `-`: đặt `1 - pct / 100` trong ngoặc.", "Sau đó nhân và làm tròn."],
    tags=["operators", "debugging"],
    starter=code("""
        def price_after_discount(price, pct):
            return round(price * 1 - pct / 100)
    """),
)


def _cups(rng, test):
    size = pick(rng, [4, 6, 8, 12])
    return {"cups": [(ri(rng, 20, 200),)], "box_size": [(size,)]}


P714 = P(
    "714", "cups-per-box", "Carry Boxes Needed for an Order", "Số hộp đựng ly cần cho một đơn", "easy", "W", "pack_cups",
    [scalar("cups", "INTEGER", "number of cups in a big order", "số ly của một đơn lớn"),
     scalar("box_size", "INTEGER", "cups that fit in one carry box", "số ly vừa một hộp")],
    _cups,
    "A company orders many drinks. Staff pack them into carry boxes of the same size.",
    "Một công ty đặt nhiều ly nước. Nhân viên xếp vào các hộp đựng cùng cỡ.",
    ["Return the number of **full** boxes and the cups left over.", "Use `//` (whole division) and `%` (remainder)."],
    ["Trả về số hộp **đầy** và số ly còn lẻ.", "Dùng `//` (chia lấy phần nguyên) và `%` (chia lấy dư)."],
    "A tuple `(full_boxes, cups_left)`, two ints.", "Một tuple `(số_hộp_đầy, số_ly_lẻ)`, hai số nguyên.",
    code("""
        def pack_cups(cups, box_size):
            full_boxes = cups // box_size
            cups_left = cups % box_size
            return (full_boxes, cups_left)
    """),
    [Wrong("true_division", "uses / instead of //: 12.5 boxes is not a number of full boxes",
           "dùng / thay vì //: 12.5 hộp không phải số hộp đầy",
           code("""
               def pack_cups(cups, box_size):
                   return (cups / box_size, cups % box_size)
           """)),
     Wrong("swapped", "returns the two numbers in the wrong order", "trả về hai số sai thứ tự",
           code("""
               def pack_cups(cups, box_size):
                   return (cups % box_size, cups // box_size)
           """))],
    ["`cups // box_size` gives the full boxes.", "`cups % box_size` gives the remainder.", "Return both in a tuple, in that order."],
    ["`cups // box_size` cho số hộp đầy.", "`cups % box_size` cho phần dư.", "Trả về cả hai trong một tuple, đúng thứ tự."],
    tags=["operators", "tuple"],
)


def _text_numbers(rng, test):
    return {"a": [(str(ri(rng, 10, 900)),)], "b": [(str(ri(rng, 10, 900)),)]}


P715 = P(
    "715", "text-to-numbers", "Convert Numbers Stored as Text", "Chuyển số bị lưu dạng text", "easy", "W", "add_text_numbers",
    [scalar("a", "TEXT", "cups sold in the morning, as text, e.g. '120'", "số ly bán buổi sáng, dạng chữ, ví dụ '120'"),
     scalar("b", "TEXT", "cups sold in the afternoon, as text", "số ly bán buổi chiều, dạng chữ")],
    _text_numbers,
    "The point-of-sale export stores numbers as text. Add the morning and afternoon cups.",
    "File xuất từ máy bán hàng lưu số dưới dạng chữ. Cộng số ly buổi sáng và buổi chiều.",
    ["Convert both values with `int()` before adding.", "Return a number."],
    ["Chuyển cả hai giá trị bằng `int()` trước khi cộng.", "Trả về một số."],
    "An `int`: total cups.", "Một số `int`: tổng số ly.",
    code("""
        def add_text_numbers(a, b):
            return int(a) + int(b)
    """),
    [Wrong("concatenates", "adds the texts: '120' + '35' = '12035' (string concatenation)",
           "cộng hai chuỗi: '120' + '35' = '12035' (nối chuỗi)",
           code("""
               def add_text_numbers(a, b):
                   return a + b
           """)),
     Wrong("converts_late", "converts after concatenating: int('120' + '35') = 12035",
           "chuyển kiểu sau khi nối: int('120' + '35') = 12035",
           code("""
               def add_text_numbers(a, b):
                   return int(a + b)
           """))],
    ["`int('120')` turns text into the number 120.", "Convert each argument first, then add."],
    ["`int('120')` biến chuỗi thành số 120.", "Chuyển từng đối số trước, rồi mới cộng."],
    tags=["types", "casting"],
)


def _break_even(rng, test):
    price = ri(rng, 30, 60) * 1000
    unit = ri(rng, 8, 20) * 1000
    fixed = ri(rng, 15, 60) * 1_000_000 + ri(rng, 1, 999) * 1000
    return {"fixed_cost": [(fixed,)], "price": [(price,)], "unit_cost": [(unit,)]}


P716 = P(
    "716", "break-even-cups", "Break-Even Cups", "Số ly cần bán để hòa vốn", "medium", "W", "break_even",
    [scalar("fixed_cost", "INTEGER", "rent + salaries of the month (VND)", "tiền thuê + lương của tháng (VND)"),
     scalar("price", "INTEGER", "selling price of one cup", "giá bán một ly"),
     scalar("unit_cost", "INTEGER", "ingredients cost of one cup", "chi phí nguyên liệu một ly")],
    _break_even,
    "How many cups must BeanBox sell this month to cover its fixed costs?",
    "BeanBox phải bán bao nhiêu ly trong tháng để bù đủ chi phí cố định?",
    ["Profit per cup = price − unit_cost.", "Cups needed = fixed_cost / profit per cup, rounded **up** "
     "(you cannot sell 0.3 cup, and rounding down would not cover the cost).", "Hint: `math.ceil()`."],
    ["Lãi mỗi ly = price − unit_cost.", "Số ly cần bán = fixed_cost / lãi mỗi ly, làm tròn **lên** "
     "(không bán được 0.3 ly, làm tròn xuống thì không đủ bù chi phí).", "Gợi ý: `math.ceil()`."],
    "An `int`: the number of cups.", "Một số `int`: số ly cần bán.",
    code("""
        import math


        def break_even(fixed_cost, price, unit_cost):
            profit_per_cup = price - unit_cost
            return math.ceil(fixed_cost / profit_per_cup)
    """),
    [Wrong("round_half", "uses round(): 1250.3 cups becomes 1250, which does not cover the cost",
           "dùng round(): 1250.3 ly thành 1250, chưa đủ bù chi phí",
           code("""
               def break_even(fixed_cost, price, unit_cost):
                   return round(fixed_cost / (price - unit_cost))
           """)),
     Wrong("uses_price", "divides by the price instead of the profit per cup", "chia cho giá bán thay vì lãi mỗi ly",
           code("""
               import math


               def break_even(fixed_cost, price, unit_cost):
                   return math.ceil(fixed_cost / price)
           """))],
    ["Compute the profit of one cup.", "Divide the fixed cost by it.", "Round up with `math.ceil` (add `import math`)."],
    ["Tính lãi của một ly.", "Lấy chi phí cố định chia cho lãi đó.", "Làm tròn lên bằng `math.ceil` (thêm `import math`)."],
    tags=["arithmetic", "math"],
)


def _day(rng, test):
    return {
        "price": [(ri(rng, 30, 59) * 1000,)],
        "cups": [(ri(rng, 80, 400),)],
        "cost_per_cup": [(ri(rng, 9, 19) * 1000,)],
        "vat_rate": [(pick(rng, [0.08, 0.1]),)],
    }


P717 = P(
    "717", "daily-sales-summary", "Daily Sales Summary", "Tổng kết doanh số ngày", "hard", "C", "day_summary",
    [scalar("price", "INTEGER", "price of one cup, VAT included", "giá một ly, đã gồm VAT"),
     scalar("cups", "INTEGER", "cups sold today", "số ly bán hôm nay"),
     scalar("cost_per_cup", "INTEGER", "ingredients cost of one cup", "chi phí nguyên liệu một ly"),
     scalar("vat_rate", "NUMERIC", "VAT rate, e.g. 0.08", "thuế suất VAT, ví dụ 0.08")],
    _day,
    "The owner wants three numbers at closing time. Prices already **include** VAT.",
    "Cuối ngày chủ quán muốn biết ba con số. Giá bán đã **bao gồm** VAT.",
    ["`revenue` = price × cups (VAT included).", "`vat` = revenue − revenue / (1 + vat_rate), rounded to 0 decimals.",
     "`profit` = revenue − vat − cost_per_cup × cups.", "Return a dict with the keys in this order."],
    ["`revenue` = price × cups (đã gồm VAT).", "`vat` = revenue − revenue / (1 + vat_rate), làm tròn 0 chữ số.",
     "`profit` = revenue − vat − cost_per_cup × cups.", "Trả về dict với các khóa theo đúng thứ tự."],
    "A dict `{'revenue': ..., 'vat': ..., 'profit': ...}` of ints.", "Một dict `{'revenue': ..., 'vat': ..., 'profit': ...}` gồm các số nguyên.",
    code("""
        def day_summary(price, cups, cost_per_cup, vat_rate):
            revenue = price * cups
            vat = round(revenue - revenue / (1 + vat_rate))
            profit = revenue - vat - cost_per_cup * cups
            return {"revenue": revenue, "vat": vat, "profit": profit}
    """),
    [Wrong("vat_on_top", "computes VAT as revenue × rate, as if prices excluded VAT",
           "tính VAT bằng revenue × thuế suất, như thể giá chưa gồm VAT",
           code("""
               def day_summary(price, cups, cost_per_cup, vat_rate):
                   revenue = price * cups
                   vat = round(revenue * vat_rate)
                   profit = revenue - vat - cost_per_cup * cups
                   return {"revenue": revenue, "vat": vat, "profit": profit}
           """)),
     Wrong("profit_keeps_vat", "forgets to remove VAT from the profit", "quên trừ VAT khỏi lợi nhuận",
           code("""
               def day_summary(price, cups, cost_per_cup, vat_rate):
                   revenue = price * cups
                   vat = round(revenue - revenue / (1 + vat_rate))
                   profit = revenue - cost_per_cup * cups
                   return {"revenue": revenue, "vat": vat, "profit": profit}
           """))],
    ["Compute the revenue first: the other two numbers use it.", "VAT inside a VAT-included amount: revenue − revenue / (1 + rate).",
     "Build the dict with the three keys."],
    ["Tính doanh thu trước: hai số còn lại dùng nó.", "VAT nằm trong số tiền đã gồm VAT: revenue − revenue / (1 + rate).",
     "Tạo dict với ba khóa."],
    tags=["variables", "dict"],
)


# ============================================================ Topic 2: strings (ThreadLine fashion shop)

FIRST = ["an", "binh", "chi", "dung", "giang", "hoa", "khanh", "linh", "minh", "nam", "phuong", "quan", "thao", "vy"]
LAST = ["nguyen", "tran", "le", "pham", "hoang", "vo", "dang", "bui"]


def _names(rng, test):
    out = []
    for _ in range(ri(rng, 5, 8)):
        parts = [pick(rng, LAST), pick(rng, FIRST)]
        sep = pick(rng, [" ", "  ", "   "])
        name = sep.join(parts)
        name = name.upper() if rng.random() < 0.3 else name
        out.append((pick(rng, ["", " ", "  "]) + name + pick(rng, ["", " "]),))
    return {"names": out}


P721 = P(
    "721", "clean-customer-names", "Clean Customer Names", "Làm sạch tên khách hàng", "easy", "F", "clean_names",
    [lst("names", "TEXT", "customer name typed by staff", "tên khách do nhân viên nhập")],
    _names,
    "Staff type customer names quickly: extra spaces between words and random capital letters.",
    "Nhân viên gõ tên khách rất nhanh: thừa khoảng trắng giữa các từ và viết hoa lung tung.",
    ["Keep one space between words: `' '.join(name.split())`.", "Capitalise each word with `.title()`.",
     "Return a new list in the same order."],
    ["Chỉ giữ một khoảng trắng giữa các từ: `' '.join(name.split())`.", "Viết hoa chữ cái đầu mỗi từ bằng `.title()`.",
     "Trả về list mới theo đúng thứ tự."],
    "A list of cleaned names (str).", "List các tên đã làm sạch (str).",
    code("""
        def clean_names(names):
            cleaned = []
            for name in names:
                cleaned.append(" ".join(name.split()).title())
            return cleaned
    """),
    [Wrong("strip_only", "only strip(): the extra spaces **inside** the name stay", "chỉ dùng strip(): khoảng trắng thừa **bên trong** tên vẫn còn",
           code("""
               def clean_names(names):
                   return [name.strip().title() for name in names]
           """)),
     Wrong("capitalize", "uses capitalize(): only the first word gets a capital letter", "dùng capitalize(): chỉ từ đầu tiên được viết hoa",
           code("""
               def clean_names(names):
                   return [" ".join(name.split()).capitalize() for name in names]
           """))],
    ["`name.split()` splits on any run of spaces and drops the empty parts.", "`' '.join(...)` glues the words with one space.",
     "`.title()` capitalises every word."],
    ["`name.split()` tách theo mọi cụm khoảng trắng và bỏ phần rỗng.", "`' '.join(...)` nối các từ bằng một khoảng trắng.",
     "`.title()` viết hoa mọi từ."],
    tags=["strings", "split-join"],
    starter=code("""
        def clean_names(names):
            cleaned = []
            for name in names:
                one_space = " ".join(name.___())
                cleaned.append(one_space.___())
            return cleaned
    """),
)

CITIES = ["HCM", "HN", "DN", "CT", "HP"]


def _codes(rng, test):
    return {"codes": [(f"{pick(rng, CITIES)}-{ri(rng, 1, 99999):05d}-{pick(rng, ['A', 'B', 'C'])}",) for _ in range(ri(rng, 5, 8))]}


P722 = P(
    "722", "order-code-parts", "Split Order Codes", "Tách mã đơn hàng", "easy", "W", "code_parts",
    [lst("codes", "TEXT", "order code like 'HCM-00123-B' (city, number, warehouse)", "mã đơn dạng 'HCM-00123-B' (thành phố, số, kho)")],
    _codes,
    "Every order code has three parts separated by `-`: city, order number and warehouse.",
    "Mỗi mã đơn có ba phần ngăn cách bởi `-`: thành phố, số đơn và kho.",
    ["For each code return a tuple `(city, number, warehouse)`.", "The number must be an `int` (`'00123'` → `123`)."],
    ["Với mỗi mã trả về tuple `(thành_phố, số_đơn, kho)`.", "Số đơn phải là `int` (`'00123'` → `123`)."],
    "A list of tuples `(str, int, str)`, one per code.", "List các tuple `(str, int, str)`, mỗi mã một tuple.",
    code("""
        def code_parts(codes):
            result = []
            for c in codes:
                city, number, warehouse = c.split("-")
                result.append((city, int(number), warehouse))
            return result
    """),
    [Wrong("number_as_text", "keeps the order number as text '00123'", "giữ số đơn dạng chữ '00123'",
           code("""
               def code_parts(codes):
                   return [tuple(c.split("-")) for c in codes]
           """)),
     Wrong("fixed_slices", "slices a fixed length for the city (c[:2]): breaks for 3-letter cities like 'HCM'",
           "cắt độ dài cố định cho thành phố (c[:2]): sai với thành phố 3 chữ như 'HCM'",
           code("""
               def code_parts(codes):
                   return [(c[:2], int(c.split("-")[1]), c[-1]) for c in codes]
           """))],
    ["`c.split('-')` returns the three parts.", "Unpack them into three variables.", "Convert the number with `int()`."],
    ["`c.split('-')` trả về ba phần.", "Gán ra ba biến (unpacking).", "Chuyển số đơn bằng `int()`."],
    tags=["strings", "split", "tuple"],
)


def _phones(rng, test):
    return {"phones": [("0" + str(pick(rng, [3, 5, 7, 8, 9])) + "".join(str(ri(rng, 0, 9)) for _ in range(8)),) for _ in range(ri(rng, 4, 7))]}


P723 = P(
    "723", "fix-the-phone-mask", "Fix the Phone Number Mask", "Sửa lỗi che số điện thoại", "easy", "B", "mask_phones",
    [lst("phones", "TEXT", "10-digit phone number", "số điện thoại 10 chữ số")],
    _phones,
    "Reports must hide customers' phone numbers: show only the **last 3 digits**, every other digit becomes `*`.",
    "Báo cáo phải che số điện thoại khách: chỉ hiện **3 số cuối**, các số còn lại thành `*`.",
    ["`'0912345678'` → `'*******678'` (same length as the number).", "Fix the slicing in the starter code."],
    ["`'0912345678'` → `'*******678'` (cùng độ dài với số gốc).", "Sửa phần cắt chuỗi trong code mẫu."],
    "A list of masked numbers (str).", "List các số đã che (str).",
    code("""
        def mask_phones(phones):
            masked = []
            for p in phones:
                masked.append("*" * (len(p) - 3) + p[-3:])
            return masked
    """),
    [Wrong("shows_first", "p[:3] keeps the first 3 digits instead of the last 3", "p[:3] giữ 3 số đầu thay vì 3 số cuối",
           code("""
               def mask_phones(phones):
                   masked = []
                   for p in phones:
                       masked.append("*" * (len(p) - 3) + p[:3])
                   return masked
           """)),
     Wrong("fixed_stars", "always 3 stars: the masked number is shorter than the phone number", "luôn 3 dấu sao: số đã che ngắn hơn số gốc",
           code("""
               def mask_phones(phones):
                   return ["***" + p[-3:] for p in phones]
           """))],
    ["Negative indexes count from the end: `p[-3:]` is the last 3 characters.", "`'*' * n` repeats a star n times."],
    ["Chỉ số âm đếm từ cuối: `p[-3:]` là 3 ký tự cuối.", "`'*' * n` lặp dấu sao n lần."],
    tags=["strings", "slicing", "debugging"],
    starter=code("""
        def mask_phones(phones):
            masked = []
            for p in phones:
                masked.append("*" * (len(p) - 3) + p[:3])
            return masked
    """),
)


def _amounts_money(rng, test):
    return {"amounts": [(ri(rng, 1, 999) * pick(rng, [1000, 10000, 1]) + ri(rng, 0, 9) * 100,) for _ in range(ri(rng, 4, 7))]}


P724 = P(
    "724", "format-money", "Format Money Amounts", "Định dạng số tiền", "easy", "W", "format_vnd",
    [lst("amounts", "INTEGER", "amount in đồng", "số tiền (đồng)")],
    _amounts_money,
    "Invoices show amounts with a comma every three digits and the unit `đ`.",
    "Hóa đơn hiển thị số tiền với dấu phẩy mỗi ba chữ số và đơn vị `đ`.",
    ["`1250000` → `'1,250,000 đ'`.", "Use an f-string with the format `{x:,}`."],
    ["`1250000` → `'1,250,000 đ'`.", "Dùng f-string với định dạng `{x:,}`."],
    "A list of formatted strings.", "List các chuỗi đã định dạng.",
    code("""
        def format_vnd(amounts):
            return [f"{a:,} đ" for a in amounts]
    """),
    [Wrong("no_separator", "forgets the thousands separator: '1250000 đ'", "quên dấu phân cách hàng nghìn: '1250000 đ'",
           code("""
               def format_vnd(amounts):
                   return [f"{a} đ" for a in amounts]
           """)),
     Wrong("decimals", "uses {a:,.2f}: shows '.00' that invoices do not have", "dùng {a:,.2f}: hiện '.00' mà hóa đơn không có",
           code("""
               def format_vnd(amounts):
                   return [f"{a:,.2f} đ" for a in amounts]
           """))],
    ["Inside an f-string, `{a:,}` adds the separators.", "Append ` đ` after the number."],
    ["Trong f-string, `{a:,}` thêm dấu phân cách.", "Thêm ` đ` sau số."],
    tags=["strings", "f-string", "format"],
)

CATS = ["shirt", "trousers", "dress", "jacket", "skirt"]
COLORS = ["black", "white", "navy", "beige", "red", "green"]


def _skus(rng, test):
    return {"products": [(pick(rng, CATS), pick(rng, ["s", "m", "l", "xl"]), pick(rng, COLORS)) for _ in range(ri(rng, 4, 7))]}


P725 = P(
    "725", "build-sku", "Build SKU Codes", "Tạo mã SKU", "medium", "W", "build_skus",
    [Arg("products", "records", [("category", "TEXT", "category name, lower case", "tên nhóm hàng, chữ thường"),
                                ("size", "TEXT", "size: s, m, l, xl", "cỡ: s, m, l, xl"),
                                ("color", "TEXT", "color name", "tên màu")])],
    _skus,
    "The warehouse needs a short code for every product variant.",
    "Kho cần một mã ngắn cho mỗi biến thể sản phẩm.",
    ["SKU = first 3 letters of the category + `-` + size + `-` + first 3 letters of the color.",
     "Everything in upper case: `('shirt', 'm', 'black')` → `'SHI-M-BLA'`."],
    ["SKU = 3 chữ đầu của nhóm hàng + `-` + cỡ + `-` + 3 chữ đầu của màu.",
     "Tất cả viết hoa: `('shirt', 'm', 'black')` → `'SHI-M-BLA'`."],
    "A list of SKU strings.", "List các mã SKU.",
    code("""
        def build_skus(products):
            skus = []
            for p in products:
                sku = f"{p['category'][:3]}-{p['size']}-{p['color'][:3]}"
                skus.append(sku.upper())
            return skus
    """),
    [Wrong("lower", "forgets .upper(): 'shi-m-bla'", "quên .upper(): 'shi-m-bla'",
           code("""
               def build_skus(products):
                   return [f"{p['category'][:3]}-{p['size']}-{p['color'][:3]}" for p in products]
           """)),
     Wrong("no_dashes", "joins the parts without '-'", "nối các phần mà không có '-'",
           code("""
               def build_skus(products):
                   return [(p["category"][:3] + p["size"] + p["color"][:3]).upper() for p in products]
           """))],
    ["Each product is a dict: read `p['category']`, `p['size']`, `p['color']`.", "Slice `[:3]`, glue with an f-string, then `.upper()`."],
    ["Mỗi sản phẩm là một dict: đọc `p['category']`, `p['size']`, `p['color']`.", "Cắt `[:3]`, nối bằng f-string rồi `.upper()`."],
    tags=["strings", "f-string", "dict"],
)


def _reviews(rng, test):
    words = ["great", "fast", "nice", "slow", "ok", "beautiful", "small", "big"]
    rows = []
    for _ in range(ri(rng, 5, 8)):
        text = " ".join(pick(rng, words) for _ in range(ri(rng, 3, 7)))
        for _ in range(ri(rng, 0, 3)):
            pos = ri(rng, 0, len(text))
            text = text[:pos] + " " + pick(rng, ["freeship", "FreeShip", "FREESHIP"]) + " " + text[pos:]
        rows.append((" ".join(text.split()),))
    return {"reviews": rows, "keyword": [("freeship",)]}


P726 = P(
    "726", "count-a-keyword", "Count a Keyword in Reviews", "Đếm từ khóa trong review", "medium", "W", "count_keyword",
    [lst("reviews", "TEXT", "one customer review", "một đánh giá của khách"),
     scalar("keyword", "TEXT", "keyword to count, lower case", "từ khóa cần đếm, chữ thường")],
    _reviews,
    "Marketing wants to know how often customers mention free shipping in their reviews.",
    "Marketing muốn biết khách nhắc đến miễn phí vận chuyển bao nhiêu lần trong các đánh giá.",
    ["Count every occurrence of `keyword` in all reviews together.", "Ignore letter case: `FreeShip` counts.",
     "Hint: `text.lower().count(keyword)`."],
    ["Đếm mọi lần xuất hiện của `keyword` trong tất cả đánh giá.", "Không phân biệt hoa thường: `FreeShip` cũng được tính.",
     "Gợi ý: `text.lower().count(keyword)`."],
    "An `int`: the total count.", "Một số `int`: tổng số lần.",
    code("""
        def count_keyword(reviews, keyword):
            total = 0
            for r in reviews:
                total += r.lower().count(keyword)
            return total
    """),
    [Wrong("case_sensitive", "counts only the lower-case spelling (FreeShip, FREESHIP are missed)", "chỉ đếm cách viết thường (bỏ sót FreeShip, FREESHIP)",
           code("""
               def count_keyword(reviews, keyword):
                   return sum(r.count(keyword) for r in reviews)
           """)),
     Wrong("counts_reviews", "counts reviews that contain the keyword, not occurrences", "đếm số đánh giá có từ khóa, không phải số lần xuất hiện",
           code("""
               def count_keyword(reviews, keyword):
                   return sum(1 for r in reviews if keyword in r.lower())
           """))],
    ["Lower-case each review.", "`.count(keyword)` counts the occurrences in one review.", "Add them up."],
    ["Chuyển từng đánh giá về chữ thường.", "`.count(keyword)` đếm số lần trong một đánh giá.", "Cộng dồn lại."],
    tags=["strings", "count"],
)


def _items(rng, test):
    names = ["linen shirt", "denim jacket", "silk scarf", "wool skirt", "cotton tee", "leather belt"]
    chosen = list(rng.choice(names, size=ri(rng, 2, 4), replace=False))
    return {"items": [(n if rng.random() < 0.5 else n.upper(), ri(rng, 1, 4), ri(rng, 9, 89) * 10000) for n in chosen]}


P727 = P(
    "727", "invoice-lines", "Build Invoice Lines", "Tạo các dòng hóa đơn", "hard", "C", "invoice_lines",
    [Arg("items", "records", [("name", "TEXT", "product name", "tên sản phẩm"),
                             ("qty", "INTEGER", "quantity", "số lượng"),
                             ("price", "INTEGER", "unit price (VND)", "đơn giá (VND)")])],
    _items,
    "Print-ready invoice text for one order.",
    "Nội dung hóa đơn sẵn sàng để in cho một đơn hàng.",
    ["One line per item: `'<Name> x<qty>: <amount> đ'` with the name in title case and the amount = qty × price "
     "formatted with commas, e.g. `'Linen Shirt x2: 780,000 đ'`.",
     "A last line `'TOTAL: <sum> đ'` with the sum of all amounts."],
    ["Mỗi sản phẩm một dòng: `'<Tên> x<sl>: <thành tiền> đ'`, tên viết hoa chữ đầu mỗi từ, thành tiền = qty × price "
     "có dấu phẩy, ví dụ `'Linen Shirt x2: 780,000 đ'`.",
     "Dòng cuối `'TOTAL: <tổng> đ'` là tổng thành tiền."],
    "A list of strings: the item lines, then the TOTAL line.", "List các chuỗi: các dòng sản phẩm, rồi dòng TOTAL.",
    code("""
        def invoice_lines(items):
            lines = []
            total = 0
            for it in items:
                amount = it["qty"] * it["price"]
                total += amount
                lines.append(f"{it['name'].title()} x{it['qty']}: {amount:,} đ")
            lines.append(f"TOTAL: {total:,} đ")
            return lines
    """),
    [Wrong("unit_price", "shows the unit price instead of qty × price", "hiện đơn giá thay vì qty × price",
           code("""
               def invoice_lines(items):
                   lines = [f"{it['name'].title()} x{it['qty']}: {it['price']:,} đ" for it in items]
                   total = sum(it["qty"] * it["price"] for it in items)
                   return lines + [f"TOTAL: {total:,} đ"]
           """)),
     Wrong("no_total", "forgets the TOTAL line", "quên dòng TOTAL",
           code("""
               def invoice_lines(items):
                   return [f"{it['name'].title()} x{it['qty']}: {it['qty'] * it['price']:,} đ" for it in items]
           """))],
    ["Loop over the items, compute each amount and keep a running total.", "Build each line with an f-string (`.title()`, `{x:,}`).",
     "After the loop, append the TOTAL line."],
    ["Duyệt các sản phẩm, tính thành tiền và cộng dồn tổng.", "Tạo từng dòng bằng f-string (`.title()`, `{x:,}`).",
     "Sau vòng lặp, thêm dòng TOTAL."],
    tags=["strings", "f-string", "loops"],
)


# ============================================================ Topic 3: conditions (FreshCart)

def _order_values(rng, test):
    vals = [ri(rng, 5, 60) * 10000 for _ in range(ri(rng, 6, 9))]
    vals[ri(rng, 0, len(vals) - 1)] = 300000  # boundary
    return {"order_values": [(v,) for v in vals]}


P731 = P(
    "731", "free-shipping", "Free Shipping Eligibility", "Kiểm tra điều kiện miễn phí ship", "easy", "F", "shipping_fees",
    [lst("order_values", "INTEGER", "order value (VND)", "giá trị đơn (VND)")],
    _order_values,
    "FreshCart ships for free when the order is worth **300,000 đ or more**; otherwise shipping costs 30,000 đ.",
    "FreshCart miễn phí giao hàng khi đơn **từ 300.000 đ trở lên**; còn lại phí giao là 30.000 đ.",
    ["Return the shipping fee of every order, in the same order.", "Exactly 300,000 đ ships for free."],
    ["Trả về phí giao của từng đơn, đúng thứ tự.", "Đơn đúng 300.000 đ được miễn phí."],
    "A list of ints (0 or 30000).", "List các số nguyên (0 hoặc 30000).",
    code("""
        def shipping_fees(order_values):
            fees = []
            for v in order_values:
                if v >= 300000:
                    fees.append(0)
                else:
                    fees.append(30000)
            return fees
    """),
    [Wrong("strict", "uses > instead of >=: a 300,000 đ order is charged", "dùng > thay vì >=: đơn 300.000 đ vẫn bị tính phí",
           code("""
               def shipping_fees(order_values):
                   return [0 if v > 300000 else 30000 for v in order_values]
           """)),
     Wrong("inverted", "the condition is reversed: big orders pay, small ones are free", "điều kiện bị đảo: đơn lớn trả phí, đơn nhỏ miễn phí",
           code("""
               def shipping_fees(order_values):
                   return [30000 if v >= 300000 else 0 for v in order_values]
           """))],
    ["`if v >= 300000:` is the free-shipping case.", "`else` covers every other order."],
    ["`if v >= 300000:` là trường hợp miễn phí.", "`else` là mọi đơn còn lại."],
    tags=["conditions", "if-else"],
    starter=code("""
        def shipping_fees(order_values):
            fees = []
            for v in order_values:
                if v ___ 300000:
                    fees.append(___)
                else:
                    fees.append(___)
            return fees
    """),
)


def _spends(rng, test):
    vals = [ri(rng, 1, 15) * 1_000_000 + ri(rng, 0, 9) * 100_000 for _ in range(ri(rng, 6, 9))]
    vals[0] = 10_000_000
    vals[-1] = 5_000_000
    return {"spends": [(v,) for v in vals]}


P732 = P(
    "732", "fix-the-membership-tier", "Fix the Membership Tier", "Sửa lỗi xếp hạng thành viên", "easy", "B", "tiers",
    [lst("spends", "INTEGER", "amount spent this year (VND)", "tổng chi tiêu trong năm (VND)")],
    _spends,
    "Gold from 10,000,000 đ, Silver from 5,000,000 đ, Member below that. The code gives almost everyone the same tier.",
    "Gold từ 10.000.000 đ, Silver từ 5.000.000 đ, dưới mức đó là Member. Code đang cho gần như mọi người cùng một hạng.",
    ["Return `'Gold'`, `'Silver'` or `'Member'` for each customer.", "Fix the order of the conditions."],
    ["Trả về `'Gold'`, `'Silver'` hoặc `'Member'` cho từng khách.", "Sửa thứ tự các điều kiện."],
    "A list of tier names.", "List tên hạng.",
    code("""
        def tiers(spends):
            result = []
            for s in spends:
                if s >= 10_000_000:
                    result.append("Gold")
                elif s >= 5_000_000:
                    result.append("Silver")
                else:
                    result.append("Member")
            return result
    """),
    [Wrong("order", "checks Silver first: every Gold customer stops at the Silver test", "kiểm Silver trước: khách Gold dừng ở điều kiện Silver",
           code("""
               def tiers(spends):
                   result = []
                   for s in spends:
                       if s >= 5_000_000:
                           result.append("Silver")
                       elif s >= 10_000_000:
                           result.append("Gold")
                       else:
                           result.append("Member")
                   return result
           """))],
    ["`if/elif` stops at the first true condition.", "So test the highest threshold first."],
    ["`if/elif` dừng ở điều kiện đúng đầu tiên.", "Vì vậy hãy kiểm ngưỡng cao nhất trước."],
    tags=["conditions", "elif", "debugging"],
    starter=code("""
        def tiers(spends):
            result = []
            for s in spends:
                if s >= 5_000_000:
                    result.append("Silver")
                elif s >= 10_000_000:
                    result.append("Gold")
                else:
                    result.append("Member")
            return result
    """),
)


def _zones(rng, test):
    return {"orders": [(pick(rng, ["inner", "outer", "remote"]), round(float(rng.uniform(0.3, 6)), 1)) for _ in range(ri(rng, 6, 9))]}


P733 = P(
    "733", "shipping-fee-by-zone", "Shipping Fee by Zone", "Phí ship theo khu vực", "easy", "W", "zone_fees",
    [Arg("orders", "records", [("zone", "TEXT", "inner, outer or remote", "inner, outer hoặc remote"),
                              ("weight", "NUMERIC", "parcel weight (kg)", "cân nặng kiện hàng (kg)")])],
    _zones,
    "The fee depends on the delivery zone, plus a surcharge for heavy parcels.",
    "Phí giao phụ thuộc khu vực, cộng thêm phụ phí cho kiện nặng.",
    ["Base fee: inner 15,000 đ, outer 25,000 đ, remote 40,000 đ.", "Parcels **heavier than 3 kg** pay 10,000 đ more."],
    ["Phí cơ bản: inner 15.000 đ, outer 25.000 đ, remote 40.000 đ.", "Kiện **nặng hơn 3 kg** trả thêm 10.000 đ."],
    "A list of fees (int), one per order.", "List phí giao (int), mỗi đơn một phí.",
    code("""
        def zone_fees(orders):
            fees = []
            for o in orders:
                if o["zone"] == "inner":
                    fee = 15000
                elif o["zone"] == "outer":
                    fee = 25000
                else:
                    fee = 40000
                if o["weight"] > 3:
                    fee += 10000
                fees.append(fee)
            return fees
    """),
    [Wrong("elif_surcharge", "puts the weight check in the same if/elif chain: heavy inner parcels lose their base fee",
           "đặt điều kiện cân nặng chung chuỗi if/elif: kiện nặng mất phí cơ bản",
           code("""
               def zone_fees(orders):
                   fees = []
                   for o in orders:
                       if o["weight"] > 3:
                           fee = 10000
                       elif o["zone"] == "inner":
                           fee = 15000
                       elif o["zone"] == "outer":
                           fee = 25000
                       else:
                           fee = 40000
                       fees.append(fee)
                   return fees
           """)),
     Wrong("no_surcharge", "forgets the heavy-parcel surcharge", "quên phụ phí kiện nặng",
           code("""
               def zone_fees(orders):
                   base = {"inner": 15000, "outer": 25000, "remote": 40000}
                   return [base[o["zone"]] for o in orders]
           """))],
    ["An if/elif/else chain picks the base fee.", "A **separate** `if` adds the surcharge."],
    ["Chuỗi if/elif/else chọn phí cơ bản.", "Một `if` **riêng** cộng phụ phí."],
    tags=["conditions", "elif"],
)


def _approve(rng, test):
    rows = [(bool(rng.random() < 0.7), bool(rng.random() < 0.6), bool(rng.random() < 0.4)) for _ in range(ri(rng, 7, 10))]
    rows[0] = (False, False, True)
    return {"orders": rows}


P734 = P(
    "734", "approve-orders", "Approve Orders", "Duyệt đơn hàng", "medium", "W", "approve",
    [Arg("orders", "records", [("paid", "BOOLEAN", "the customer has paid", "khách đã thanh toán"),
                              ("in_stock", "BOOLEAN", "all items are in stock", "đủ hàng trong kho"),
                              ("backorder_ok", "BOOLEAN", "the customer accepts waiting for stock", "khách chấp nhận chờ hàng về")])],
    _approve,
    "An order is approved when it is paid **and** either in stock or the customer accepts a backorder.",
    "Đơn được duyệt khi đã thanh toán **và** (còn hàng hoặc khách chấp nhận chờ hàng).",
    ["Return `True` / `False` for each order.", "Mind the parentheses: `and` binds tighter than `or`."],
    ["Trả về `True` / `False` cho từng đơn.", "Chú ý dấu ngoặc: `and` được tính trước `or`."],
    "A list of bools.", "List các giá trị bool.",
    code("""
        def approve(orders):
            return [o["paid"] and (o["in_stock"] or o["backorder_ok"]) for o in orders]
    """),
    [Wrong("precedence", "no parentheses: an unpaid order with backorder_ok is approved", "thiếu ngoặc: đơn chưa thanh toán nhưng chấp nhận chờ hàng vẫn được duyệt",
           code("""
               def approve(orders):
                   return [o["paid"] and o["in_stock"] or o["backorder_ok"] for o in orders]
           """)),
     Wrong("all_and", "requires paid and in stock and backorder", "đòi cả ba điều kiện cùng đúng",
           code("""
               def approve(orders):
                   return [o["paid"] and o["in_stock"] and o["backorder_ok"] for o in orders]
           """))],
    ["Write the rule as `paid and (in_stock or backorder_ok)`.", "Evaluate it for each order."],
    ["Viết quy tắc thành `paid and (in_stock or backorder_ok)`.", "Tính cho từng đơn."],
    tags=["conditions", "boolean"],
)


def _kpi_pcts(rng, test):
    vals = [round(float(rng.uniform(0.5, 1.3)), 3) for _ in range(ri(rng, 6, 9))]
    vals[0], vals[1], vals[2] = 1.0, 0.9, 0.75
    rng.shuffle(vals)
    return {"attainments": [(v,) for v in vals]}


P735 = P(
    "735", "grade-kpi", "Grade KPI Attainment", "Xếp loại mức đạt KPI", "medium", "W", "kpi_grades",
    [lst("attainments", "NUMERIC", "actual / target, e.g. 0.93", "thực tế / mục tiêu, ví dụ 0.93")],
    _kpi_pcts,
    "Store managers get a grade from their KPI attainment.",
    "Quản lý cửa hàng được xếp loại theo mức đạt KPI.",
    ["A from 1.0 (100%), B from 0.9, C from 0.75, D below 0.75.", "The boundaries belong to the higher grade (0.9 is B)."],
    ["A từ 1.0 (100%), B từ 0.9, C từ 0.75, D dưới 0.75.", "Giá trị đúng ngưỡng thuộc hạng cao hơn (0.9 là B)."],
    "A list of letters 'A'-'D'.", "List các chữ 'A'-'D'.",
    code("""
        def kpi_grades(attainments):
            grades = []
            for a in attainments:
                if a >= 1.0:
                    grades.append("A")
                elif a >= 0.9:
                    grades.append("B")
                elif a >= 0.75:
                    grades.append("C")
                else:
                    grades.append("D")
            return grades
    """),
    [Wrong("strict", "uses > at the boundaries: exactly 100% becomes B", "dùng > ở các ngưỡng: đúng 100% thành B",
           code("""
               def kpi_grades(attainments):
                   out = []
                   for a in attainments:
                       if a > 1.0:
                           out.append("A")
                       elif a > 0.9:
                           out.append("B")
                       elif a > 0.75:
                           out.append("C")
                       else:
                           out.append("D")
                   return out
           """)),
     Wrong("percent_scale", "compares with 100 / 90 / 75 as if the values were percents", "so sánh với 100 / 90 / 75 như thể giá trị là phần trăm",
           code("""
               def kpi_grades(attainments):
                   out = []
                   for a in attainments:
                       out.append("A" if a >= 100 else "B" if a >= 90 else "C" if a >= 75 else "D")
                   return out
           """))],
    ["Test from the highest threshold down.", "Use `>=` so a value on the boundary gets the higher grade."],
    ["Kiểm từ ngưỡng cao xuống thấp.", "Dùng `>=` để giá trị đúng ngưỡng nhận hạng cao hơn."],
    tags=["conditions", "boundaries"],
)


def _qtys(rng, test):
    vals: list = [ri(rng, -3, 12) for _ in range(ri(rng, 8, 13))]
    vals[0] = 0
    vals[ri(rng, 1, len(vals) - 1)] = None
    return {"quantities": [(v,) for v in vals]}


P736 = P(
    "736", "validate-quantity", "Validate Quantities", "Kiểm tra số lượng hợp lệ", "medium", "W", "check_quantities",
    [lst("quantities", "INTEGER", "quantity typed in an order form (may be empty)", "số lượng nhập trong form đặt hàng (có thể trống)")],
    _qtys,
    "Before an order is saved, every quantity must be checked.",
    "Trước khi lưu đơn, mọi số lượng phải được kiểm tra.",
    ["Empty (`None`) → `'missing'`.", "0 or negative → `'invalid'`.", "Positive → `'ok'`.",
     "Careful: 0 is not missing, it is invalid."],
    ["Trống (`None`) → `'missing'`.", "0 hoặc âm → `'invalid'`.", "Dương → `'ok'`.",
     "Cẩn thận: 0 không phải trống, mà là không hợp lệ."],
    "A list of labels.", "List các nhãn.",
    code("""
        def check_quantities(quantities):
            labels = []
            for q in quantities:
                if q is None:
                    labels.append("missing")
                elif q <= 0:
                    labels.append("invalid")
                else:
                    labels.append("ok")
            return labels
    """),
    [Wrong("falsy_zero", "`if not q` treats 0 as missing (0 is falsy)", "`if not q` coi 0 là trống (0 là falsy)",
           code("""
               def check_quantities(quantities):
                   labels = []
                   for q in quantities:
                       if not q:
                           labels.append("missing")
                       elif q < 0:
                           labels.append("invalid")
                       else:
                           labels.append("ok")
                   return labels
           """)),
     Wrong("zero_ok", "uses q < 0: a quantity of 0 is accepted", "dùng q < 0: số lượng 0 vẫn được chấp nhận",
           code("""
               def check_quantities(quantities):
                   return ["missing" if q is None else "invalid" if q < 0 else "ok" for q in quantities]
           """))],
    ["Check `None` first with `is None` (comparing None with a number fails).", "Then `<= 0`, else ok."],
    ["Kiểm `None` trước bằng `is None` (so sánh None với số sẽ lỗi).", "Sau đó `<= 0`, còn lại là ok."],
    tags=["conditions", "none", "truthiness"],
)


def _vouchers(rng, test):
    rows = []
    for _ in range(ri(rng, 6, 9)):
        rows.append((ri(rng, 10, 160) * 10000, bool(rng.random() < 0.35), ri(rng, 1, 9)))
    rows[0] = (2_000_000, False, 6)
    rows[1] = (150_000, True, 2)
    return {"orders": rows}


P737 = P(
    "737", "best-voucher", "Pick the Best Voucher", "Chọn voucher có lợi nhất", "hard", "C", "best_vouchers",
    [Arg("orders", "records", [("total", "INTEGER", "order total (VND)", "tổng đơn (VND)"),
                              ("is_new", "BOOLEAN", "first order of the customer", "đơn đầu tiên của khách"),
                              ("items", "INTEGER", "number of items", "số món")])],
    _vouchers,
    "Checkout applies the single voucher that saves the customer the most.",
    "Khi thanh toán, hệ thống áp đúng một voucher giúp khách tiết kiệm nhiều nhất.",
    ["`NEW50`: 50,000 đ for a new customer whose order is at least 200,000 đ.",
     "`BIG10`: 10% of orders from 1,000,000 đ, at most 150,000 đ.",
     "`MULTI`: 30,000 đ for orders with 5 items or more.",
     "Pick the largest discount; on a tie keep the first in the order NEW50, BIG10, MULTI.",
     "No voucher applies → `(None, 0)`."],
    ["`NEW50`: giảm 50.000 đ cho khách mới có đơn từ 200.000 đ.",
     "`BIG10`: giảm 10% cho đơn từ 1.000.000 đ, tối đa 150.000 đ.",
     "`MULTI`: giảm 30.000 đ cho đơn từ 5 món.",
     "Chọn mức giảm lớn nhất; nếu bằng nhau giữ voucher đứng trước theo thứ tự NEW50, BIG10, MULTI.",
     "Không voucher nào áp dụng → `(None, 0)`."],
    "A list of tuples `(voucher_code, discount)`.", "List các tuple `(mã_voucher, số_tiền_giảm)`.",
    code("""
        def best_vouchers(orders):
            result = []
            for o in orders:
                best_code, best = None, 0
                if o["is_new"] and o["total"] >= 200_000 and 50_000 > best:
                    best_code, best = "NEW50", 50_000
                if o["total"] >= 1_000_000:
                    big = min(round(o["total"] * 0.1), 150_000)
                    if big > best:
                        best_code, best = "BIG10", big
                if o["items"] >= 5 and 30_000 > best:
                    best_code, best = "MULTI", 30_000
                result.append((best_code, best))
            return result
    """),
    [Wrong("no_cap", "forgets the 150,000 đ cap of BIG10", "quên mức tối đa 150.000 đ của BIG10",
           code("""
               def best_vouchers(orders):
                   result = []
                   for o in orders:
                       code_, best = None, 0
                       if o["is_new"] and o["total"] >= 200_000 and 50_000 > best:
                           code_, best = "NEW50", 50_000
                       if o["total"] >= 1_000_000 and round(o["total"] * 0.1) > best:
                           code_, best = "BIG10", round(o["total"] * 0.1)
                       if o["items"] >= 5 and 30_000 > best:
                           code_, best = "MULTI", 30_000
                       result.append((code_, best))
                   return result
           """)),
     Wrong("first_match", "uses if/elif: takes the first voucher that applies, not the best one",
           "dùng if/elif: lấy voucher đầu tiên áp dụng được, không phải voucher tốt nhất",
           code("""
               def best_vouchers(orders):
                   result = []
                   for o in orders:
                       if o["is_new"] and o["total"] >= 200_000:
                           result.append(("NEW50", 50_000))
                       elif o["total"] >= 1_000_000:
                           result.append(("BIG10", min(round(o["total"] * 0.1), 150_000)))
                       elif o["items"] >= 5:
                           result.append(("MULTI", 30_000))
                       else:
                           result.append((None, 0))
                   return result
           """))],
    ["Start each order with `(None, 0)`.", "Check each voucher with its own `if` and keep it when it beats the current best.",
     "Use `>` (not `>=`) so ties keep the earlier voucher."],
    ["Mỗi đơn bắt đầu với `(None, 0)`.", "Kiểm từng voucher bằng một `if` riêng và giữ lại nếu tốt hơn mức hiện tại.",
     "Dùng `>` (không phải `>=`) để khi bằng nhau giữ voucher đứng trước."],
    tags=["conditions", "max"],
)


# ============================================================ Topic 4: loops (TeaTime bubble tea)

def _sales(rng, test, n=(7, 14)):
    return [ri(rng, 30, 160) * 100000 for _ in range(ri(rng, *n))]


P741 = P(
    "741", "sum-daily-sales", "Total Daily Sales", "Tổng doanh số các ngày", "easy", "F", "total_sales",
    [lst("sales", "INTEGER", "revenue of one day (VND)", "doanh thu một ngày (VND)")],
    lambda rng, t: {"sales": [(v,) for v in _sales(rng, t)]},
    "TeaTime's manager wants the total revenue of the period, computed with a loop.",
    "Quản lý TeaTime muốn tính tổng doanh thu của giai đoạn bằng vòng lặp.",
    ["Start a running total at 0 **before** the loop.", "Add every day inside the loop.", "Tip: this exercise practises the loop; `sum()` gives the same result and is also accepted."],
    ["Khởi tạo biến tổng bằng 0 **trước** vòng lặp.", "Cộng từng ngày trong vòng lặp.", "Gợi ý: bài này để luyện vòng lặp; dùng `sum()` cho cùng kết quả và cũng được chấm đúng."],
    "An `int`: the total.", "Một số `int`: tổng doanh thu.",
    code("""
        def total_sales(sales):
            total = 0
            for s in sales:
                total += s
            return total
    """),
    [Wrong("reset_inside", "sets total = 0 inside the loop: only the last day is kept", "đặt total = 0 trong vòng lặp: chỉ còn ngày cuối",
           code("""
               def total_sales(sales):
                   for s in sales:
                       total = 0
                       total += s
                   return total
           """)),
     Wrong("skips_first", "loops over sales[1:]: the first day is missing", "duyệt sales[1:]: thiếu ngày đầu tiên",
           code("""
               def total_sales(sales):
                   total = 0
                   for s in sales[1:]:
                       total += s
                   return total
           """))],
    ["Accumulator pattern: `total = 0`, then `total += s` for each item."],
    ["Mẫu tích lũy: `total = 0`, rồi `total += s` cho từng phần tử."],
    tags=["loops", "accumulator"],
    starter=code("""
        def total_sales(sales):
            total = ___
            for s in ___:
                total ___ s
            return total
    """),
)


def _avg_sales(rng, test):
    if test == "sample_3":
        return {"sales": []}
    return {"sales": [(v,) for v in _sales(rng, test, (3, 9))]}


P742 = P(
    "742", "fix-the-average", "Fix the Average", "Sửa lỗi tính trung bình", "easy", "B", "average_sales",
    [lst("sales", "INTEGER", "revenue of one day (VND)", "doanh thu một ngày (VND)")],
    _avg_sales,
    "The average daily revenue is too high, and a new store with no sales yet makes the code crash.",
    "Doanh thu trung bình ngày đang bị cao hơn thực tế, và cửa hàng mới chưa có doanh thu làm code bị lỗi.",
    ["Average = total / number of days, rounded to 0 decimals.", "No days (empty list) → return 0."],
    ["Trung bình = tổng / số ngày, làm tròn 0 chữ số.", "Không có ngày nào (list rỗng) → trả về 0."],
    "An `int`: the average.", "Một số `int`: giá trị trung bình.",
    code("""
        def average_sales(sales):
            if len(sales) == 0:
                return 0
            total = 0
            for s in sales:
                total += s
            return round(total / len(sales))
    """),
    [Wrong("n_minus_one", "divides by len(sales) - 1", "chia cho len(sales) - 1",
           code("""
               def average_sales(sales):
                   if len(sales) == 0:
                       return 0
                   total = 0
                   for s in sales:
                       total += s
                   return round(total / (len(sales) - 1)) if len(sales) > 1 else total
           """))],
    ["Guard the empty case first: `if len(sales) == 0: return 0`.", "Divide by `len(sales)`, not `len(sales) - 1`."],
    ["Xử lý trường hợp rỗng trước: `if len(sales) == 0: return 0`.", "Chia cho `len(sales)`, không phải `len(sales) - 1`."],
    tags=["loops", "average", "debugging"],
    starter=code("""
        def average_sales(sales):
            total = 0
            for s in sales:
                total += s
            return round(total / (len(sales) - 1))
    """),
)


def _best(rng, test):
    vals = _sales(rng, test)
    m = max(vals)
    vals.insert(ri(rng, 0, len(vals)), m)  # the best value appears twice: the first day counts
    return {"sales": [(v,) for v in vals]}


P743 = P(
    "743", "best-day", "Best Sales Day", "Ngày bán tốt nhất", "easy", "W", "best_day",
    [lst("sales", "INTEGER", "revenue of day 1, 2, 3...", "doanh thu ngày 1, 2, 3...")],
    _best,
    "Find the best day of the period, practising a loop.",
    "Tìm ngày bán tốt nhất của giai đoạn, luyện tập vòng lặp.",
    ["Days are numbered from 1.", "If several days share the best revenue, return the **first** one.",
     "Tip: try a loop first; `max()` and `.index()` give the same result and are also accepted."],
    ["Ngày được đánh số từ 1.", "Nếu nhiều ngày cùng doanh thu cao nhất, trả về ngày **đầu tiên**.",
     "Gợi ý: hãy thử viết bằng vòng lặp trước; dùng `max()` và `.index()` cho cùng kết quả và cũng được chấm đúng."],
    "A tuple `(day_number, revenue)`.", "Một tuple `(số_ngày, doanh_thu)`.",
    code("""
        def best_day(sales):
            best_i, best_v = 0, sales[0]
            for i, v in enumerate(sales):
                if v > best_v:
                    best_i, best_v = i, v
            return (best_i + 1, best_v)
    """),
    [Wrong("ties_last", "uses >=: returns the last best day instead of the first", "dùng >=: trả về ngày tốt nhất cuối cùng thay vì đầu tiên",
           code("""
               def best_day(sales):
                   best_i, best_v = 0, sales[0]
                   for i, v in enumerate(sales):
                       if v >= best_v:
                           best_i, best_v = i, v
                   return (best_i + 1, best_v)
           """)),
     Wrong("zero_based", "returns the 0-based index (day 1 shows as 0)", "trả về chỉ số bắt đầu từ 0 (ngày 1 thành 0)",
           code("""
               def best_day(sales):
                   best_i, best_v = 0, sales[0]
                   for i, v in enumerate(sales):
                       if v > best_v:
                           best_i, best_v = i, v
                   return (best_i, best_v)
           """))],
    ["Keep the best value and its position while looping with `enumerate`.", "Replace them only when a day is strictly better (`>`).",
     "Add 1 to the index for the day number."],
    ["Giữ giá trị tốt nhất và vị trí khi duyệt bằng `enumerate`.", "Chỉ thay khi một ngày tốt hơn hẳn (`>`).",
     "Cộng 1 vào chỉ số để ra số ngày."],
    tags=["loops", "enumerate", "max"],
)


def _savings(rng, test):
    return {"deposit": [(ri(rng, 2, 10) * 1_000_000,)], "rate": [(pick(rng, [0.004, 0.005, 0.006, 0.0075]),)],
            "goal": [(ri(rng, 30, 150) * 1_000_000,)]}


P744 = P(
    "744", "months-to-goal", "Months to Reach a Savings Goal", "Số tháng để đạt mục tiêu tiết kiệm", "medium", "W", "months_to_goal",
    [scalar("deposit", "INTEGER", "amount saved at the end of each month (VND)", "số tiền gửi thêm cuối mỗi tháng (VND)"),
     scalar("rate", "NUMERIC", "monthly interest rate, e.g. 0.005", "lãi suất mỗi tháng, ví dụ 0.005"),
     scalar("goal", "INTEGER", "savings goal (VND)", "mục tiêu tiết kiệm (VND)")],
    _savings,
    "A barista saves to open her own kiosk. How many months until the balance reaches the goal?",
    "Một nhân viên pha chế tiết kiệm để mở ki-ốt riêng. Sau bao nhiêu tháng số dư đạt mục tiêu?",
    ["Start at balance 0.", "Each month: `balance = balance * (1 + rate) + deposit`.",
     "Return the first month when `balance >= goal`. A `while` loop fits best here (any approach with the right result is accepted)."],
    ["Bắt đầu với số dư 0.", "Mỗi tháng: `balance = balance * (1 + rate) + deposit`.",
     "Trả về tháng đầu tiên mà `balance >= goal`. Vòng lặp `while` hợp nhất cho bài này (cách làm nào cho đúng kết quả cũng được chấm đúng)."],
    "An `int`: the number of months.", "Một số `int`: số tháng.",
    code("""
        def months_to_goal(deposit, rate, goal):
            balance = 0
            months = 0
            while balance < goal:
                balance = balance * (1 + rate) + deposit
                months += 1
            return months
    """),
    [Wrong("no_interest", "ignores interest: only adds the deposits", "bỏ qua lãi: chỉ cộng tiền gửi",
           code("""
               def months_to_goal(deposit, rate, goal):
                   balance, months = 0, 0
                   while balance < goal:
                       balance += deposit
                       months += 1
                   return months
           """)),
     Wrong("simple_interest", "adds interest only on the deposits of the month, not on the balance", "chỉ tính lãi trên tiền gửi tháng đó, không trên số dư",
           code("""
               def months_to_goal(deposit, rate, goal):
                   balance, months = 0, 0
                   while balance < goal:
                       balance = balance + deposit * (1 + rate)
                       months += 1
                   return months
           """))],
    ["`while balance < goal:` repeats until the goal is reached.", "Update the balance with interest, then count the month."],
    ["`while balance < goal:` lặp đến khi đạt mục tiêu.", "Cập nhật số dư có lãi, rồi đếm thêm một tháng."],
    tags=["loops", "while"],
)


P745 = P(
    "745", "running-total", "Running Total of Revenue", "Doanh thu lũy kế", "medium", "W", "running_total",
    [lst("sales", "INTEGER", "revenue of one day (VND)", "doanh thu một ngày (VND)")],
    lambda rng, t: {"sales": [(v,) for v in _sales(rng, t)]},
    "The dashboard shows month-to-date revenue for every day.",
    "Dashboard hiển thị doanh thu lũy kế từ đầu tháng cho từng ngày.",
    ["Item i of the result = sum of days 1..i.", "Same length as the input."],
    ["Phần tử thứ i của kết quả = tổng các ngày 1..i.", "Cùng độ dài với đầu vào."],
    "A list of ints.", "List các số nguyên.",
    code("""
        def running_total(sales):
            result = []
            total = 0
            for s in sales:
                total += s
                result.append(total)
            return result
    """),
    [Wrong("append_before", "appends before adding: shifted by one day and starts at 0", "append trước khi cộng: lệch một ngày và bắt đầu từ 0",
           code("""
               def running_total(sales):
                   result, total = [], 0
                   for s in sales:
                       result.append(total)
                       total += s
                   return result
           """)),
     Wrong("final_only", "returns only the final total", "chỉ trả về tổng cuối",
           code("""
               def running_total(sales):
                   total = 0
                   for s in sales:
                       total += s
                   return [total]
           """))],
    ["Keep a running total.", "Append it to the result list **after** adding each day."],
    ["Giữ biến tổng lũy kế.", "Thêm nó vào list kết quả **sau khi** cộng từng ngày."],
    tags=["loops", "list"],
)


def _below(rng, test):
    target = ri(rng, 60, 120) * 100000
    vals = [ri(rng, target // 100000, 170) * 100000 for _ in range(ri(rng, 8, 14))]
    if test != "sample_3":
        for k in range(ri(rng, 2, 4)):
            vals[ri(rng, 1, len(vals) - 1)] = ri(rng, 20, target // 100000 - 1) * 100000
    return {"sales": [(v,) for v in vals], "target": [(target,)]}


P746 = P(
    "746", "first-day-below-target", "First Day Below Target", "Ngày đầu tiên dưới chỉ tiêu", "medium", "W", "first_below",
    [lst("sales", "INTEGER", "revenue of day 1, 2, 3...", "doanh thu ngày 1, 2, 3..."),
     scalar("target", "INTEGER", "daily revenue target (VND)", "mục tiêu doanh thu ngày (VND)")],
    _below,
    "Area managers call a store as soon as it misses its daily target.",
    "Quản lý khu vực gọi cho cửa hàng ngay khi cửa hàng không đạt mục tiêu ngày.",
    ["Return the number (from 1) of the first day with revenue below the target.", "Stop looping as soon as you find it (`break` or `return`).",
     "No such day → `-1`."],
    ["Trả về số thứ tự (từ 1) của ngày đầu tiên doanh thu dưới mục tiêu.", "Dừng vòng lặp ngay khi tìm thấy (`break` hoặc `return`).",
     "Không có ngày nào → `-1`."],
    "An `int`: a day number or -1.", "Một số `int`: số ngày hoặc -1.",
    code("""
        def first_below(sales, target):
            for i, s in enumerate(sales, start=1):
                if s < target:
                    return i
            return -1
    """),
    [Wrong("last_below", "keeps looping: returns the last day below target", "vẫn lặp tiếp: trả về ngày dưới mục tiêu cuối cùng",
           code("""
               def first_below(sales, target):
                   day = -1
                   for i, s in enumerate(sales, start=1):
                       if s < target:
                           day = i
                   return day
           """)),
     Wrong("zero_based", "returns the 0-based position", "trả về vị trí bắt đầu từ 0",
           code("""
               def first_below(sales, target):
                   for i, s in enumerate(sales):
                       if s < target:
                           return i
                   return -1
           """))],
    ["`enumerate(sales, start=1)` gives day numbers from 1.", "`return` inside the loop stops at the first match.",
     "After the loop, nothing was found: return -1."],
    ["`enumerate(sales, start=1)` cho số ngày bắt đầu từ 1.", "`return` trong vòng lặp dừng ở ngày đầu tiên thỏa.",
     "Sau vòng lặp nghĩa là không tìm thấy: trả về -1."],
    tags=["loops", "break", "enumerate"],
)


def _weekly(rng, test):
    target = ri(rng, 70, 110) * 100000
    return {"sales": [(ri(rng, 40, 160) * 100000,) for _ in range(28)], "target": [(target,)]}


P747 = P(
    "747", "weekly-report", "Weekly Sales Report", "Báo cáo doanh số theo tuần", "hard", "C", "weekly_report",
    [lst("sales", "INTEGER", "revenue of each of the 28 days", "doanh thu của 28 ngày"),
     scalar("target", "INTEGER", "daily target (VND)", "mục tiêu ngày (VND)")],
    _weekly,
    "Four weeks of sales: build one summary row per week.",
    "Doanh số bốn tuần: tạo một dòng tổng kết cho mỗi tuần.",
    ["Week 1 = days 1-7, week 2 = days 8-14, and so on.",
     "For each week: `week` number, `total` revenue, `best_day` (day number 1-28 of the best day, first one on ties) "
     "and `days_on_target` (days with revenue >= target).", "Return the weeks in order as a list of dicts."],
    ["Tuần 1 = ngày 1-7, tuần 2 = ngày 8-14, v.v.",
     "Mỗi tuần: số `week`, tổng doanh thu `total`, `best_day` (số ngày 1-28 của ngày tốt nhất, ngày đầu tiên nếu bằng nhau) "
     "và `days_on_target` (số ngày doanh thu >= mục tiêu).", "Trả về các tuần theo thứ tự, dạng list các dict."],
    "A list of 4 dicts with keys `week`, `total`, `best_day`, `days_on_target`.", "List 4 dict với các khóa `week`, `total`, `best_day`, `days_on_target`.",
    code("""
        def weekly_report(sales, target):
            report = []
            for w in range(4):
                start = w * 7
                week = sales[start:start + 7]
                best = 0
                for i in range(1, 7):
                    if week[i] > week[best]:
                        best = i
                on_target = 0
                for s in week:
                    if s >= target:
                        on_target += 1
                report.append({"week": w + 1, "total": sum(week), "best_day": start + best + 1,
                               "days_on_target": on_target})
            return report
    """),
    [Wrong("best_in_week", "best_day is the position inside the week (1-7), not the day number of the month",
           "best_day là vị trí trong tuần (1-7), không phải số ngày trong tháng",
           code("""
               def weekly_report(sales, target):
                   report = []
                   for w in range(4):
                       week = sales[w * 7:w * 7 + 7]
                       best = week.index(max(week))
                       report.append({"week": w + 1, "total": sum(week), "best_day": best + 1,
                                      "days_on_target": sum(1 for s in week if s >= target)})
                   return report
           """)),
     Wrong("off_by_one", "slices sales[start:start + 6]: each week misses its last day", "cắt sales[start:start + 6]: mỗi tuần thiếu ngày cuối",
           code("""
               def weekly_report(sales, target):
                   report = []
                   for w in range(4):
                       start = w * 7
                       week = sales[start:start + 6]
                       best = week.index(max(week))
                       report.append({"week": w + 1, "total": sum(week), "best_day": start + best + 1,
                                      "days_on_target": sum(1 for s in week if s >= target)})
                   return report
           """))],
    ["Loop over the 4 weeks with `range(4)`; week w covers `sales[w*7 : w*7 + 7]`.", "Inside, find the best position and count the days on target.",
     "Convert the position in the week to a day of the month: `w*7 + position + 1`."],
    ["Duyệt 4 tuần bằng `range(4)`; tuần w gồm `sales[w*7 : w*7 + 7]`.", "Bên trong, tìm vị trí tốt nhất và đếm số ngày đạt mục tiêu.",
     "Đổi vị trí trong tuần thành ngày trong tháng: `w*7 + vị_trí + 1`."],
    tags=["loops", "nested-loops", "slicing"],
)

TOPIC_PROBLEMS = {
    T1: [P711, P712, P713, P714, P715, P716, P717],
    T2: [P721, P722, P723, P724, P725, P726, P727],
    T3: [P731, P732, P733, P734, P735, P736, P737],
    T4: [P741, P742, P743, P744, P745, P746, P747],
}
