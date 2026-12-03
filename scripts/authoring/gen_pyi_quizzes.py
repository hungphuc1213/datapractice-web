# scripts/authoring/gen_pyi_quizzes.py
"""Python for Intermediate quizzes: per topic, quiz 1 = concepts (predict the output, spot the bug),
quiz 2 = practice with drag-and-drop code ordering (Parsons problems).

Run: python scripts/authoring/gen_pyi_quizzes.py [problems_root]
"""

from __future__ import annotations

import sys
from pathlib import Path

import theory_quiz_lib
from theory_quiz_lib import order, write_quiz

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if ROOT is not None:
    theory_quiz_lib.ROOT = ROOT


def q(*a: object) -> tuple:
    return tuple(a)


# ---------------------------------------------------------------- comprehensions
write_quiz("pyi-comprehensions", 1, "Comprehensions", "Comprehension", [
    q("`[p for p in [5, 12, 8] if p > 6]` returns:", "`[p for p in [5, 12, 8] if p > 6]` trả về:", ["[12, 8]", "[5]", "[True, False, True]", "[12]"], None, 0,
      "The filter keeps the items for which the condition is True, in order.", "Điều kiện lọc giữ các phần tử thỏa điều kiện, theo đúng thứ tự."),
    q("`{s: p for s in ['A', 'B'] for p in [1, 2]}` returns:", "`{s: p for s in ['A', 'B'] for p in [1, 2]}` trả về:",
      ["{'A': 1, 'B': 2}", "{'A': 2, 'B': 2}", "{'A': [1, 2], 'B': [1, 2]}", "an error"], ["{'A': 1, 'B': 2}", "{'A': 2, 'B': 2}", "{'A': [1, 2], 'B': [1, 2]}", "một lỗi"], 1,
      "Two for clauses pair every key with every value; the last value wins. Use zip to pair by position.",
      "Hai mệnh đề for ghép mọi khóa với mọi giá trị; giá trị cuối thắng. Dùng zip để ghép theo vị trí."),
    q("Which key sorts by rating high→low, then price low→high?", "Khóa nào sắp theo điểm cao→thấp, rồi giá thấp→cao?",
      ["(p['rating'], p['price']) with reverse=True", "(-p['rating'], p['price'])", "(p['rating'], -p['price'])", "-p['rating'] - p['price']"], None, 1,
      "Negate only the criterion you want descending. reverse=True would flip the price order too.",
      "Chỉ đặt dấu trừ cho tiêu chí cần giảm dần. reverse=True sẽ đảo luôn thứ tự giá."),
    q("`all([])` returns:", "`all([])` trả về:", ["True", "False", "None", "an error"], ["True", "False", "None", "một lỗi"], 0,
      "There is no item that fails, so all() of an empty collection is True (any() is False).",
      "Không có phần tử nào sai, nên all() của tập rỗng là True (any() là False)."),
    q("`sum(1 for x in [3, 0, 7, 0] if x)` returns:", "`sum(1 for x in [3, 0, 7, 0] if x)` trả về:", ["2", "10", "4", "0"], None, 0,
      "0 is falsy, so only 3 and 7 are counted.", "0 là falsy, nên chỉ đếm 3 và 7."),
], ROOT)

write_quiz("pyi-comprehensions", 2, "Practice: write it the Pythonic way", "Luyện tập: viết theo kiểu Python", [
    order("Order the parts of a comprehension that flattens 'SKU:qty;SKU:qty' order lines.",
          "Sắp xếp các phần của comprehension tách dòng 'SKU:qty;SKU:qty'.",
          ["def order_lines(orders):", "    return [", "        (o[\"order_id\"], item.split(\":\")[0], int(item.split(\":\")[1]))",
           "        for o in orders", "        for item in o[\"items\"].split(\";\")", "    ]"],
          "Expression first, then the for clauses in the same order as nested loops.",
          "Biểu thức trước, rồi các mệnh đề for theo đúng thứ tự vòng lặp lồng.", code=True),
    order("Order the lines of the end-of-day audit.", "Sắp xếp các dòng của bước kiểm tra cuối ngày.",
          ["def audit(orders):", "    return {", "        \"all_paid\": all(o[\"paid\"] for o in orders),",
           "        \"any_unshipped\": any(not o[\"shipped\"] for o in orders),", "    }"],
          "A dict literal whose values are any() / all() over generators.", "Một dict có giá trị là any() / all() trên các generator.", code=True),
    q("`dict(zip(['G1', 'G2', 'G3'], [10, 20]))` returns:", "`dict(zip(['G1', 'G2', 'G3'], [10, 20]))` trả về:",
      ["{'G1': 10, 'G2': 20}", "{'G1': 10, 'G2': 20, 'G3': None}", "an error", "{'G1': 10, 'G2': 20, 'G3': 20}"],
      ["{'G1': 10, 'G2': 20}", "{'G1': 10, 'G2': 20, 'G3': None}", "một lỗi", "{'G1': 10, 'G2': 20, 'G3': 20}"], 0,
      "zip stops at the shorter list: check lengths when the data matters.", "zip dừng ở list ngắn hơn: hãy kiểm tra độ dài khi dữ liệu quan trọng."),
    q("Which builds the set of brands that have a product rated 4+?", "Dòng nào tạo set các thương hiệu có sản phẩm đạt từ 4 điểm?",
      ["{p['brand'] for p in products if p['rating'] >= 4}", "[p['brand'] for p in products if p['rating'] >= 4]",
       "{p['brand']: p['rating'] >= 4 for p in products}", "set(p for p in products if p['rating'] >= 4)"], None, 0,
      "Curly braces with a single expression make a set comprehension.", "Ngoặc nhọn với một biểu thức là set comprehension."),
    q("When is a normal for loop better than a comprehension?", "Khi nào vòng lặp for thường tốt hơn comprehension?",
      ["Always", "When the body has several steps, side effects or try / except", "Never", "When the list has more than 100 items"],
      ["Luôn luôn", "Khi thân vòng lặp có nhiều bước, có tác dụng phụ hoặc try / except", "Không bao giờ", "Khi list có hơn 100 phần tử"], 1,
      "Comprehensions are for building one collection from a simple expression.", "Comprehension dùng để tạo một tập dữ liệu từ một biểu thức đơn giản."),
], ROOT)

# ---------------------------------------------------------------- functions
write_quiz("pyi-functions", 1, "Functions in depth", "Hàm nâng cao", [
    q("Inside `def f(*args):`, what is `args` for `f(1, 2, 3)`?", "Trong `def f(*args):`, `args` là gì khi gọi `f(1, 2, 3)`?",
      ["[1, 2, 3]", "(1, 2, 3)", "1", "{1, 2, 3}"], None, 1, "*args collects positional arguments into a tuple.", "*args gom các đối số vị trí vào một tuple."),
    q("`def add(x, items=[]): items.append(x); return items`. What does the second call `add(2)` return after `add(1)`?",
      "`def add(x, items=[]): items.append(x); return items`. Lần gọi thứ hai `add(2)` sau `add(1)` trả về gì?",
      ["[2]", "[1, 2]", "[1]", "an error"], ["[2]", "[1, 2]", "[1]", "một lỗi"], 1,
      "The default list is created once and shared by every call.", "List mặc định chỉ được tạo một lần và dùng chung cho mọi lần gọi."),
    q("`make_discount(20)` should return:", "`make_discount(20)` nên trả về:",
      ["a number", "a function that applies 20% off", "None", "a list of prices"], ["một số", "một hàm áp dụng giảm 20%", "None", "một list giá"], 1,
      "A closure factory returns the inner function itself (without calling it).", "Hàm tạo closure trả về chính hàm bên trong (không gọi nó)."),
    q("`def f(base, *, member=False)`. Which call raises TypeError?", "`def f(base, *, member=False)`. Lời gọi nào báo TypeError?",
      ["f(10)", "f(10, member=True)", "f(10, True)", "f(base=10)"], None, 2,
      "After a bare *, parameters must be passed by name.", "Sau dấu * đứng riêng, tham số phải truyền theo tên."),
    q("Why should `with_fee(bookings)` not change the dicts it receives?", "Vì sao `with_fee(bookings)` không nên sửa các dict nó nhận vào?",
      ["It is slower", "Other code using the same data would see changed values", "Python forbids it", "Dicts cannot be changed"],
      ["Vì chậm hơn", "Code khác dùng cùng dữ liệu sẽ thấy giá trị bị thay đổi", "Python cấm điều đó", "Dict không thể thay đổi"], 1,
      "Mutating inputs creates hidden side effects; return new objects instead.", "Sửa đầu vào tạo ra tác dụng phụ ẩn; hãy trả về đối tượng mới."),
], ROOT)

write_quiz("pyi-functions", 2, "Practice: functions that build functions", "Luyện tập: hàm tạo ra hàm", [
    order("Order the lines of a closure factory.", "Sắp xếp các dòng của một hàm tạo closure.",
          ["def make_discount(pct):", "    def apply(price):", "        return round(price * (1 - pct / 100))", "    return apply"],
          "Define the inner function, then return it (no brackets).", "Định nghĩa hàm bên trong, rồi return nó (không có ngoặc).", code=True),
    order("Order the lines that fix the shared-default bug.", "Sắp xếp các dòng sửa lỗi giá trị mặc định dùng chung.",
          ["def book(seat, booked=None):", "    if booked is None:", "        booked = []", "    booked.append(seat)", "    return booked"],
          "Use None as the default and create a new list inside the function.", "Dùng None làm mặc định và tạo list mới trong hàm.", code=True),
    q("`apply_rule([100, 200], lambda p: p - 10)` with `return [rule(p) for p in prices]` gives:",
      "`apply_rule([100, 200], lambda p: p - 10)` với `return [rule(p) for p in prices]` cho ra:",
      ["[90, 190]", "[100, 200]", "[-10, -10]", "a lambda"], ["[90, 190]", "[100, 200]", "[-10, -10]", "một lambda"], 0,
      "The rule is called once per price.", "Quy tắc được gọi một lần cho mỗi giá."),
    q("`{**b, 'total': 5}` does what to `b`?", "`{**b, 'total': 5}` làm gì với `b`?",
      ["Adds 'total' to b", "Nothing: it builds a new dict", "Deletes b", "Raises an error"],
      ["Thêm 'total' vào b", "Không gì cả: nó tạo dict mới", "Xóa b", "Báo lỗi"], 1,
      "Unpacking copies the pairs into a new dict; b is untouched.", "Unpacking sao chép các cặp sang dict mới; b giữ nguyên."),
    q("Promotions 10% then 20% applied in order to 100,000 give:", "Khuyến mãi 10% rồi 20% áp lần lượt lên 100.000 cho ra:",
      ["70,000", "72,000", "80,000", "90,000"], None, 1, "100,000 × 0.9 × 0.8 = 72,000: each percent applies to the current price.",
      "100.000 × 0,9 × 0,8 = 72.000: mỗi phần trăm áp trên giá hiện tại."),
], ROOT)

# ---------------------------------------------------------------- errors
write_quiz("pyi-errors", 1, "Errors & validation", "Lỗi & kiểm tra dữ liệu", [
    q("`int('N/A')` raises:", "`int('N/A')` báo:", ["TypeError", "ValueError", "KeyError", "nothing"], ["TypeError", "ValueError", "KeyError", "không gì cả"], 1,
      "Right type (str), wrong content: ValueError.", "Đúng kiểu (str) nhưng sai nội dung: ValueError."),
    q("`int(None)` raises:", "`int(None)` báo:", ["TypeError", "ValueError", "ZeroDivisionError", "nothing"], ["TypeError", "ValueError", "ZeroDivisionError", "không gì cả"], 0,
      "None is the wrong type for int(): TypeError.", "None sai kiểu với int(): TypeError."),
    q("Why is a bare `except:` dangerous?", "Vì sao `except:` trống nguy hiểm?",
      ["It is slow", "It also hides bugs such as a misspelled key", "It does not catch ValueError", "It is a syntax error"],
      ["Vì chậm", "Nó che cả lỗi như gõ sai tên khóa", "Nó không bắt ValueError", "Nó là lỗi cú pháp"], 1,
      "It catches every exception, including KeyError from your own typo.", "Nó bắt mọi exception, kể cả KeyError do bạn gõ sai."),
    q("When does an `else:` block after `try / except` run?", "Khối `else:` sau `try / except` chạy khi nào?",
      ["Always", "Only when the try block raised nothing", "Only when an exception happened", "Never"],
      ["Luôn luôn", "Chỉ khi khối try không có exception", "Chỉ khi có exception", "Không bao giờ"], 1,
      "`finally` always runs; `else` runs only on success.", "`finally` luôn chạy; `else` chỉ chạy khi thành công."),
    q("How do you define a custom business exception?", "Định nghĩa exception nghiệp vụ tự tạo thế nào?",
      ["def InsufficientBalance(): pass", "class InsufficientBalance(Exception): pass", "raise InsufficientBalance", "InsufficientBalance = 'error'"], None, 1,
      "A class that inherits from Exception.", "Một class kế thừa từ Exception."),
], ROOT)

write_quiz("pyi-errors", 2, "Practice: validate and raise", "Luyện tập: kiểm tra và raise", [
    order("Order the lines of `withdraw` that raises errors.", "Sắp xếp các dòng của `withdraw` có raise lỗi.",
          ["def withdraw(balance, amount):", "    if amount <= 0:", "        raise ValueError(\"amount must be positive\")",
           "    if amount > balance:", "        raise InsufficientBalance(\"not enough money\")", "    return balance - amount"],
          "Check each rule and raise; return only when everything is valid.", "Kiểm tra từng quy tắc và raise; chỉ return khi mọi thứ hợp lệ.", code=True),
    order("Order the lines that turn an amount into an int or None.", "Sắp xếp các dòng đổi số tiền thành int hoặc None.",
          ["def to_int(text):", "    try:", "        return int(text)", "    except (ValueError, TypeError):", "        return None"],
          "Only the conversion is inside try; both bad text and None are handled.", "Chỉ phép chuyển kiểu nằm trong try; xử lý cả chuỗi sai và None.", code=True),
    order("Order the validation checks for an import row.", "Sắp xếp các bước kiểm tra một dòng dữ liệu nhập.",
          ["Is the amount present?", "Is it a number?", "Is it non-negative?", "Is the currency VND?"],
          "Check presence before converting, and convert before comparing.", "Kiểm tra có giá trị trước khi chuyển kiểu, chuyển kiểu trước khi so sánh.",
          items_vi=["Có số tiền không?", "Có phải số không?", "Có không âm không?", "Loại tiền có phải VND không?"]),
    q("`','.join([]) or 'ok'` returns:", "`','.join([]) or 'ok'` trả về:", ["''", "'ok'", "','", "None"], None, 1,
      "An empty string is falsy, so `or` returns 'ok'.", "Chuỗi rỗng là falsy, nên `or` trả về 'ok'."),
    q("A row passes all checks except the currency 'usd'. Its reason is:", "Một dòng qua mọi bước trừ loại tiền 'usd'. Lý do là:",
      ["not_a_number", "currency", "negative", "ok"], None, 1, "Each row stops at its first failing rule.", "Mỗi dòng dừng ở quy tắc đầu tiên bị vi phạm."),
], ROOT)

# ---------------------------------------------------------------- dates & regex
write_quiz("pyi-datetime-regex", 1, "Dates & regex", "Ngày giờ & regex", [
    q("Which format reads '15/03/2026'?", "Định dạng nào đọc được '15/03/2026'?", ["%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%d", "%d/%m/%y"], None, 1,
      "Day, month, 4-digit year (%y is a 2-digit year).", "Ngày, tháng, năm 4 chữ số (%y là năm 2 chữ số)."),
    q("`'03/03/2026' > '28/02/2026'` is:", "`'03/03/2026' > '28/02/2026'` là:", ["True", "False", "an error", "None"], ["True", "False", "một lỗi", "None"], 1,
      "Strings compare character by character: '0' < '2'. Parse dates before comparing.", "Chuỗi so sánh từng ký tự: '0' < '2'. Hãy đọc thành ngày trước khi so sánh."),
    q("`date(2026, 3, 14).weekday()` is 5. What day is it?", "`date(2026, 3, 14).weekday()` là 5. Đó là thứ mấy?",
      ["Friday", "Saturday", "Sunday", "Thursday"], ["Thứ Sáu", "Thứ Bảy", "Chủ nhật", "Thứ Năm"], 1, "0 = Monday ... 5 = Saturday, 6 = Sunday.", "0 = thứ Hai ... 5 = thứ Bảy, 6 = Chủ nhật."),
    q("Which pattern matches exactly six digits as a whole word?", "Mẫu nào khớp đúng sáu chữ số như một từ trọn vẹn?",
      [r"\d+", r"\d{6}", r"\b\d{6}\b", r"[0-6]"], None, 2, "`\\b` stops a 7-digit number from matching its first six digits.", "`\\b` ngăn số 7 chữ số khớp sáu chữ số đầu."),
    q("`re.sub(r'\\D', '', '+84 912-345')` returns:", "`re.sub(r'\\D', '', '+84 912-345')` trả về:", ["'84912345'", "'+84912345'", "' -'", "'912345'"], None, 0,
      "`\\D` matches every non-digit, which is replaced by nothing.", "`\\D` khớp mọi ký tự không phải chữ số và thay bằng chuỗi rỗng."),
], ROOT)

write_quiz("pyi-datetime-regex", 2, "Practice: dates in code", "Luyện tập: ngày giờ trong code", [
    order("Order the lines that count business days, both ends included.", "Sắp xếp các dòng đếm ngày làm việc, tính cả hai đầu.",
          ["def business_days(start, end, off):", "    day, count = start, 0", "    while day <= end:", "        if day.weekday() < 5 and day not in off:",
           "            count += 1", "        day += timedelta(days=1)", "    return count"],
          "Step day by day with timedelta; `<=` includes the end date.", "Đi từng ngày bằng timedelta; `<=` tính cả ngày cuối.", code=True),
    order("Order the lines that normalise a Vietnamese phone number.", "Sắp xếp các dòng chuẩn hóa số điện thoại Việt Nam.",
          ["def normalise(phone):", "    digits = re.sub(r\"\\D\", \"\", phone)", "    if digits.startswith(\"84\"):", "        digits = \"0\" + digits[2:]",
           "    return digits if re.fullmatch(r\"0[35789]\\d{8}\", digits) else None"],
          "Keep digits, replace the country code, then validate the whole value.", "Giữ chữ số, thay mã quốc gia, rồi kiểm tra toàn bộ giá trị.", code=True),
    q("`(datetime(2026,3,1,10,0) - datetime(2026,3,1,8,30)).total_seconds() / 60` is:",
      "`(datetime(2026,3,1,10,0) - datetime(2026,3,1,8,30)).total_seconds() / 60` bằng:", ["90.0", "1.5", "130.0", "5400.0"], None, 0,
      "1 h 30 min = 5400 s = 90 minutes.", "1 giờ 30 phút = 5400 giây = 90 phút."),
    q("Which ISO week does 2026-01-01 (a Thursday) belong to?", "Ngày 2026-01-01 (thứ Năm) thuộc tuần ISO nào?", ["2025-W53", "2026-W00", "2026-W01", "2026-W52"], None, 2,
      "Week 1 is the week containing the year's first Thursday.", "Tuần 1 là tuần chứa ngày thứ Năm đầu tiên của năm."),
    q("To check that a whole value is a valid code, use:", "Để kiểm tra cả giá trị là một mã hợp lệ, dùng:", ["re.findall", "re.search", "re.fullmatch", "re.sub"], None, 2,
      "fullmatch fails if anything extra is before or after the pattern.", "fullmatch thất bại nếu có ký tự thừa trước hoặc sau mẫu."),
], ROOT)

# ---------------------------------------------------------------- collections
write_quiz("pyi-collections", 1, "collections", "collections", [
    q("`Counter('abca').most_common(1)` returns:", "`Counter('abca').most_common(1)` trả về:", ["[('a', 2)]", "['a']", "{'a': 2}", "[('c', 1)]"], None, 0,
      "A list of (value, count) pairs.", "Một list các cặp (giá trị, số lần)."),
    q("With `d = defaultdict(list)`, what is `d['new']` before any append?", "Với `d = defaultdict(list)`, `d['new']` là gì trước khi append?",
      ["KeyError", "None", "[]", "0"], None, 2, "A missing key is created with list(), an empty list.", "Khóa chưa có được tạo bằng list(), một list rỗng."),
    q("Views [300, 200, 200, 100]: dense ranks are", "Lượt xem [300, 200, 200, 100]: dense rank là", ["1, 2, 3, 4", "1, 2, 2, 4", "1, 2, 2, 3", "1, 1, 2, 3"], None, 2,
      "Equal values share a rank; the next rank follows without a gap.", "Giá trị bằng nhau cùng hạng; hạng kế tiếp liền mạch."),
    q("Why turn a 300-item banned list into a set before checking 3,000 views?", "Vì sao đổi list 300 tài khoản bị chặn thành set trước khi kiểm 3.000 lượt xem?",
      ["Sets keep order", "`in` on a set is near-instant; on a list it scans every item", "Sets remove views", "Lists cannot use `in`"],
      ["Set giữ thứ tự", "`in` trên set gần như tức thì; trên list phải duyệt từng phần tử", "Set loại bỏ lượt xem", "List không dùng được `in`"], 1,
      "3,000 × 300 comparisons become 3,000 lookups.", "3.000 × 300 phép so sánh trở thành 3.000 lần tra cứu."),
    q("What does calling a function that contains `yield` return?", "Gọi một hàm có `yield` trả về gì?", ["A list", "The first value", "A generator object", "None"],
      ["Một list", "Giá trị đầu tiên", "Một đối tượng generator", "None"], 2, "Values are produced lazily when you iterate over it.", "Giá trị được sinh ra dần khi bạn duyệt qua nó."),
], ROOT)

write_quiz("pyi-collections", 2, "Practice: count, group, stream", "Luyện tập: đếm, gom nhóm, xử lý luồng", [
    order("Order the lines of a batching generator.", "Sắp xếp các dòng của một generator chia lô.",
          ["def batches(values, size):", "    batch = []", "    for v in values:", "        batch.append(v)", "        if len(batch) == size:",
           "            yield batch", "            batch = []  # start a new batch", "    if batch:", "        yield batch  # the last, shorter batch"],
          "Yield each full batch, then the leftover after the loop.", "Yield mỗi lô đầy, rồi phần còn lại sau vòng lặp.", code=True),
    order("Order the lines that group titles by user.", "Sắp xếp các dòng gom phim theo người dùng.",
          ["history = defaultdict(list)", "for v in views:", "    history[v[\"user\"]].append(v[\"title\"])", "result = {u: history[u] for u in sorted(history)}"],
          "Create, fill, then sort the keys.", "Tạo, điền dữ liệu, rồi sắp xếp các khóa.", code=True),
    q("`heapq.nlargest(2, [5, 1, 9, 7])` returns:", "`heapq.nlargest(2, [5, 1, 9, 7])` trả về:", ["[9, 7]", "[7, 9]", "[5, 1]", "[1, 5]"], None, 0,
      "Largest first.", "Lớn nhất trước."),
    q("`{1, 2, 3} - {2, 4}` returns:", "`{1, 2, 3} - {2, 4}` trả về:", ["{1, 3}", "{4}", "{1, 3, 4}", "{2}"], None, 0,
      "Items in the first set but not in the second.", "Phần tử có ở set thứ nhất nhưng không có ở set thứ hai."),
    q("To count a user as returning (2+ distinct days), store per user:", "Để đếm người dùng quay lại (từ 2 ngày khác nhau), lưu cho mỗi người dùng:",
      ["a count of events", "a set of days", "a list of minutes", "the last day"], ["số sự kiện", "một set các ngày", "một list số phút", "ngày cuối cùng"], 1,
      "A set ignores several events on the same day.", "Set bỏ qua nhiều sự kiện trong cùng một ngày."),
], ROOT)

# ---------------------------------------------------------------- files
write_quiz("pyi-files", 1, "CSV & JSON", "CSV & JSON", [
    q("What type is `row['qty']` from `csv.DictReader`?", "`row['qty']` từ `csv.DictReader` có kiểu gì?", ["int", "float", "str", "it depends"],
      ["int", "float", "str", "tùy dữ liệu"], 2, "DictReader returns every value as text; convert numbers yourself.", "DictReader trả mọi giá trị dạng chữ; bạn phải tự chuyển số."),
    q("Why not `line.split(',')` for CSV?", "Vì sao không dùng `line.split(',')` cho CSV?",
      ["It is slower", "Quoted fields may contain commas", "It drops the header", "It returns ints"],
      ["Vì chậm hơn", "Ô trong ngoặc kép có thể chứa dấu phẩy", "Nó bỏ dòng tiêu đề", "Nó trả về int"], 1,
      "The csv module handles quoting correctly.", "Module csv xử lý ngoặc kép đúng cách."),
    q("JSON `null` becomes in Python:", "JSON `null` trở thành gì trong Python:", ["'null'", "0", "None", "False"], None, 2,
      "null ↔ None, true ↔ True.", "null ↔ None, true ↔ True."),
    q("`json.dumps({'b': 1, 'a': 2}, sort_keys=True)` returns:", "`json.dumps({'b': 1, 'a': 2}, sort_keys=True)` trả về:",
      ['\'{"a": 2, "b": 1}\'', "{'a': 2, 'b': 1}", '\'{"b": 1, "a": 2}\'', "a dict"], ['\'{"a": 2, "b": 1}\'', "{'a': 2, 'b': 1}", '\'{"b": 1, "a": 2}\'', "một dict"], 0,
      "dumps returns text; sort_keys orders the keys A→Z.", "dumps trả về chữ; sort_keys sắp khóa A→Z."),
    q("Looking up restaurants with `lookup[row['id']]` when some ids are missing behaves like", "Tra nhà hàng bằng `lookup[row['id']]` khi thiếu vài id hoạt động như",
      ["a LEFT JOIN", "a crash or (if filtered) an INNER JOIN", "a FULL JOIN", "a UNION"], ["LEFT JOIN", "lỗi dừng chương trình hoặc (nếu lọc) INNER JOIN", "FULL JOIN", "UNION"], 1,
      "Use `.get(id, {})` to keep every order, like a LEFT JOIN.", "Dùng `.get(id, {})` để giữ mọi đơn, giống LEFT JOIN."),
], ROOT)

write_quiz("pyi-files", 2, "Practice: read, reshape, write", "Luyện tập: đọc, biến đổi, ghi", [
    order("Order the lines that read a CSV export.", "Sắp xếp các dòng đọc file CSV.",
          ["def parse_orders(csv_text):", "    rows = []", "    for r in csv.DictReader(io.StringIO(csv_text)):", "        r[\"qty\"] = int(r[\"qty\"])",
           "        rows.append(r)", "    return rows"],
          "Wrap the text in StringIO, convert numbers, collect rows.", "Bọc chữ trong StringIO, chuyển số, gom các dòng.", code=True),
    order("Order the steps of a nightly export job.", "Sắp xếp các bước của tác vụ xuất dữ liệu hằng đêm.",
          ["Read every page of the API", "Keep delivered orders", "Group by date", "Write the header line", "Write one line per date in date order"],
          "Collect all data before aggregating, then write the file.", "Gom đủ dữ liệu trước khi tổng hợp, rồi mới ghi file.",
          items_vi=["Đọc mọi trang của API", "Giữ đơn đã giao", "Gom theo ngày", "Ghi dòng tiêu đề", "Ghi mỗi ngày một dòng theo thứ tự ngày"]),
    q("`o['customer']['address']['city']` reads:", "`o['customer']['address']['city']` đọc:", ["three separate fields", "a nested field", "a list", "an index"],
      ["ba trường riêng", "một trường lồng nhau", "một list", "một chỉ số"], 1, "Each key goes one level deeper.", "Mỗi khóa đi sâu thêm một tầng."),
    q("An order with 3 items, exploded, gives how many rows?", "Một đơn có 3 món, sau khi tách, cho ra bao nhiêu dòng?", ["1", "3", "4", "0"], None, 1,
      "One row per item.", "Mỗi món một dòng."),
    q("`o['voucher']['code']` fails when voucher is null. The safe version is:", "`o['voucher']['code']` lỗi khi voucher là null. Cách an toàn là:",
      ["o['voucher'].get('code')", "o['voucher']['code'] if o['voucher'] else None", "str(o['voucher'])", "o.get('code')"], None, 1,
      "Check the optional object before reaching inside it.", "Kiểm tra đối tượng tùy chọn trước khi đi vào bên trong."),
], ROOT)

# ---------------------------------------------------------------- OOP
write_quiz("pyi-oop", 1, "Classes & objects", "Class & đối tượng", [
    q("What is `self` in a method?", "`self` trong phương thức là gì?", ["The class", "The object the method is called on", "A keyword for return", "The module"],
      ["Class", "Đối tượng mà phương thức được gọi trên đó", "Từ khóa để return", "Module"], 1, "`acc.deposit(5)` passes acc as self.", "`acc.deposit(5)` truyền acc làm self."),
    q("When does `__init__` run?", "`__init__` chạy khi nào?", ["When the class is defined", "When an object is created", "When the object is printed", "Never automatically"],
      ["Khi định nghĩa class", "Khi tạo đối tượng", "Khi in đối tượng", "Không tự động chạy"], 1, "`Account('An')` calls __init__.", "`Account('An')` gọi __init__."),
    q("`history = []` written in the class body is", "`history = []` viết trong thân class là", ["one list per object", "one list shared by every object", "a local variable", "an error"],
      ["mỗi đối tượng một list", "một list dùng chung cho mọi đối tượng", "biến cục bộ", "một lỗi"], 1,
      "Class attributes are shared; create mutable attributes in __init__.", "Thuộc tính class được dùng chung; hãy tạo thuộc tính khả biến trong __init__."),
    q("In `class SavingsAccount(Account)`, what does `super().__init__(owner, balance)` do?", "Trong `class SavingsAccount(Account)`, `super().__init__(owner, balance)` làm gì?",
      ["Creates a second object", "Runs Account's __init__ on this object", "Deletes the parent", "Copies the class"],
      ["Tạo đối tượng thứ hai", "Chạy __init__ của Account trên đối tượng này", "Xóa class cha", "Sao chép class"], 1,
      "The parent sets owner and balance; the child adds its own attributes.", "Class cha gán owner và balance; class con thêm thuộc tính riêng."),
    q("`@dataclass` writes which methods for you?", "`@dataclass` tự viết những phương thức nào?", ["__init__, __repr__, __eq__", "only __init__", "deposit and withdraw", "none"],
      ["__init__, __repr__, __eq__", "chỉ __init__", "deposit và withdraw", "không có"], 0,
      "order=True also adds comparison methods.", "order=True thêm cả các phương thức so sánh."),
], ROOT)

write_quiz("pyi-oop", 2, "Practice: build a class", "Luyện tập: viết một class", [
    order("Order the lines of the Account class.", "Sắp xếp các dòng của class Account.",
          ["class Account:", "    def __init__(self, owner, balance=0):", "        self.owner = owner", "        self.balance = balance",
           "    def deposit(self, amount):", "        self.balance += amount"],
          "Class line, constructor with attributes, then methods at the same level as __init__.",
          "Dòng class, hàm khởi tạo với các thuộc tính, rồi các phương thức cùng cấp với __init__.", code=True),
    order("Order the lines of a safe transfer.", "Sắp xếp các dòng của một lần chuyển khoản an toàn.",
          ["def transfer(self, a, b, amount):", "    if a not in self.accounts or b not in self.accounts:", "        return \"unknown_account\"",
           "    if self.accounts[a] < amount:", "        return \"insufficient\"", "    self.accounts[a] -= amount", "    self.accounts[b] += amount", "    return \"ok\""],
          "Validate everything before changing any balance.", "Kiểm tra mọi điều kiện trước khi đổi bất kỳ số dư nào.", code=True),
    q("`f\"{'An'!r}\"` gives:", "`f\"{'An'!r}\"` cho ra:", ["An", "'An'", "\"An\"", "repr"], None, 1, "!r uses repr(), which adds quotes to strings.", "!r dùng repr(), thêm dấu nháy cho chuỗi."),
    q("A refused withdrawal should", "Một lần rút tiền bị từ chối nên", ["set the balance to 0", "leave the balance unchanged and say so", "raise SystemExit", "withdraw half"],
      ["đặt số dư về 0", "giữ nguyên số dư và báo lại", "raise SystemExit", "rút một nửa"], 1, "Return False (or raise) without changing state.", "Trả về False (hoặc raise) mà không thay đổi trạng thái."),
    q("With `@dataclass(order=True)` and fields (txn_id, date, amount), sorting compares", "Với `@dataclass(order=True)` và các trường (txn_id, date, amount), sắp xếp so sánh",
      ["date first", "txn_id first", "amount first", "nothing"], ["date trước", "txn_id trước", "amount trước", "không gì cả"], 1,
      "Fields are compared in declaration order; add a sort_key first or use compare=False.", "Các trường so sánh theo thứ tự khai báo; thêm sort_key lên đầu hoặc dùng compare=False."),
], ROOT)

# ---------------------------------------------------------------- NumPy
write_quiz("pyi-numpy-pipeline", 1, "NumPy", "NumPy", [
    q("`np.array([1, 2, 3]) * 2` returns:", "`np.array([1, 2, 3]) * 2` trả về:", ["array([2, 4, 6])", "[1, 2, 3, 1, 2, 3]", "an error", "6"],
      ["array([2, 4, 6])", "[1, 2, 3, 1, 2, 3]", "một lỗi", "6"], 0, "Arithmetic applies to every element (a list would repeat).", "Phép tính áp cho từng phần tử (list sẽ bị lặp lại)."),
    q("Which mask selects readings below 2 OR above 8?", "Mặt nạ nào chọn số đo dưới 2 HOẶC trên 8?",
      ["t < 2 or t > 8", "(t < 2) | (t > 8)", "(t < 2) & (t > 8)", "t < 2 | t > 8"], None, 1,
      "Use | with parentheses; `or` does not work element-wise.", "Dùng | kèm dấu ngoặc; `or` không hoạt động theo từng phần tử."),
    q("For a matrix with rows = warehouses, `grid.mean(axis=1)` gives", "Với ma trận có dòng = kho, `grid.mean(axis=1)` cho ra",
      ["one mean per warehouse", "one mean per hour", "one number", "an error"], ["mỗi kho một trung bình", "mỗi giờ một trung bình", "một số", "một lỗi"], 0,
      "axis=1 collapses the columns, leaving one value per row.", "axis=1 gộp các cột, còn mỗi dòng một giá trị."),
    q("`np.array([4.0, np.nan]).mean()` returns:", "`np.array([4.0, np.nan]).mean()` trả về:", ["4.0", "2.0", "nan", "an error"], ["4.0", "2.0", "nan", "một lỗi"], 2,
      "Any NaN makes the result NaN; use np.nanmean.", "Có NaN thì kết quả là NaN; hãy dùng np.nanmean."),
    q("Why not replace missing temperatures with 0?", "Vì sao không thay nhiệt độ bị thiếu bằng 0?",
      ["0 is not a float", "0 °C is a real reading: it creates false alerts and lowers the mean", "NumPy forbids it", "It is slower"],
      ["0 không phải số thực", "0 °C là số đo thật: tạo cảnh báo giả và kéo trung bình xuống", "NumPy cấm điều đó", "Vì chậm hơn"], 1,
      "Missing must stay missing (NaN) and be counted separately.", "Giá trị thiếu phải giữ là thiếu (NaN) và đếm riêng."),
], ROOT)

write_quiz("pyi-numpy-pipeline", 2, "Practice: a mini pipeline", "Luyện tập: một pipeline nhỏ", [
    order("Order the steps of the cold-chain pipeline.", "Sắp xếp các bước của pipeline chuỗi lạnh.",
          ["Load the raw readings", "Mark missing temperatures as NaN", "Group readings by warehouse", "Compute KPIs with masks and NaN-aware functions",
           "Report one sorted row per warehouse"],
          "Load → clean → group → compute → report.", "Load → làm sạch → gom nhóm → tính toán → báo cáo.",
          items_vi=["Nạp số đo thô", "Đánh dấu nhiệt độ thiếu là NaN", "Gom số đo theo kho", "Tính KPI bằng mặt nạ và hàm xử lý NaN", "Báo cáo mỗi kho một dòng đã sắp xếp"]),
    order("Order the lines of a warehouse summary.", "Sắp xếp các dòng tóm tắt một kho.",
          ["def summary(arr):", "    missing = int(np.isnan(arr).sum())", "    ok = arr[~np.isnan(arr)]", "    alerts = int(((ok < 2) | (ok > 8)).sum())",
           "    return (missing, round(float(ok.mean()), 2), alerts)"],
          "Count NaN, keep the available values, then compute on them.", "Đếm NaN, giữ giá trị có sẵn, rồi tính trên chúng.", code=True),
    q("`np.where(t > 8, 'warning', 'ok')` returns", "`np.where(t > 8, 'warning', 'ok')` trả về", ["one label", "an array of labels", "the indexes above 8", "True / False"],
      ["một nhãn", "một mảng nhãn", "các chỉ số trên 8", "True / False"], 1, "One label per element.", "Mỗi phần tử một nhãn."),
    q("`(np.array([1, 5, 9]) > 4).sum()` returns:", "`(np.array([1, 5, 9]) > 4).sum()` trả về:", ["2", "14", "3", "True"], None, 0,
      "True counts as 1: two values are above 4.", "True tính là 1: có hai giá trị lớn hơn 4."),
    q("Nested labels: which condition must be checked first?", "Gắn nhãn lồng nhau: điều kiện nào phải kiểm trước?",
      ["the most common", "the most severe (alert)", "ok", "any order works"], ["phổ biến nhất", "nghiêm trọng nhất (alert)", "ok", "thứ tự nào cũng được"], 1,
      "An alert reading is also outside 2-8; checking warning first would hide it.", "Số đo alert cũng nằm ngoài 2-8; kiểm warning trước sẽ che mất nó."),
], ROOT)

print("pyi quizzes written")
