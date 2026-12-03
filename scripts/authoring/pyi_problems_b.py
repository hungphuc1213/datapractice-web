# scripts/authoring/pyi_problems_b.py
"""Python for Intermediate, topics 5-8 (python-85n .. python-88n): collections, files (CSV / JSON),
object-oriented basics, NumPy & a data pipeline."""

from __future__ import annotations

import json

from pyb_problems_a import lst, pick, ri, scalar
from pyfunc_authoring import Arg, P, Wrong, code

T5, T6, T7, T8 = "pyi-collections", "pyi-files", "pyi-oop", "pyi-numpy-pipeline"

GENRES = ["drama", "comedy", "action", "anime", "documentary", "kids", "horror", "romance"]
SHOWS = ["Mekong Nights", "Saigon Diaries", "Lotus Code", "Red River", "Hanoi Heist", "Ocean Glass", "Pho Stories", "Monsoon",
         "Sky Lanterns", "Bamboo Wall", "Neon Alley", "Tide Line"]

# ============================================================ Topic 5: collections (StreamBox)


def _genre_views(rng, t):
    weights = rng.dirichlet([1.0] * len(GENRES))
    return {"genres": [(str(rng.choice(GENRES, p=weights)),) for _ in range(ri(rng, 30, 60))], "n": [(int(pick(rng, [3, 4])),)]}


P851 = P(
    "851", "most-watched-genres", "Most-Watched Genres (Counter)", "Thể loại được xem nhiều nhất (Counter)", "easy", "R", "top_genres",
    [lst("genres", "TEXT", "genre of one view", "thể loại của một lượt xem"), scalar("n", "INTEGER", "how many genres to return", "số thể loại cần trả về")],
    _genre_views,
    "The starter counts with a dict and sorts by hand. Rewrite it with `collections.Counter`.",
    "Code mẫu đếm bằng dict và tự sắp xếp. Hãy viết lại bằng `collections.Counter`.",
    ["Return the `n` most common genres as `(genre, views)`, most viewed first.", "On a tie keep the genre seen first in the data (what `most_common` does).",
     "Use `Counter(...).most_common(n)`."],
    ["Trả về `n` thể loại phổ biến nhất dạng `(thể_loại, lượt_xem)`, nhiều nhất trước.", "Bằng nhau thì giữ thể loại xuất hiện trước trong dữ liệu (đúng như `most_common`).",
     "Dùng `Counter(...).most_common(n)`."],
    "A list of tuples.", "List các tuple.",
    code("""
        from collections import Counter


        def top_genres(genres, n):
            return Counter(genres).most_common(n)
    """),
    [Wrong("least", "takes the last n of most_common(): the least watched", "lấy n phần tử cuối của most_common(): ít xem nhất",
           code("""
               from collections import Counter


               def top_genres(genres, n):
                   return Counter(genres).most_common()[-n:]
           """)),
     Wrong("alpha_ties", "sorts ties by name instead of first appearance", "sắp các thể loại bằng nhau theo tên thay vì thứ tự xuất hiện",
           code("""
               from collections import Counter


               def top_genres(genres, n):
                   return sorted(Counter(genres).most_common(), key=lambda kv: (-kv[1], kv[0]))[:n]
           """))],
    ["`Counter(list)` counts every value.", "`.most_common(n)` returns the n biggest counts, ties in first-seen order."],
    ["`Counter(list)` đếm mọi giá trị.", "`.most_common(n)` trả về n giá trị đếm lớn nhất, bằng nhau theo thứ tự xuất hiện."],
    tags=["counter", "refactor"],
    required=["call:.most_common"],
    starter=code("""
        def top_genres(genres, n):
            counts = {}
            for g in genres:
                counts[g] = counts.get(g, 0) + 1
            result = []
            for g, c in counts.items():
                result.append((g, c))
            result.sort(key=lambda x: -x[1])
            return result[:n]
    """),
)


def _user_views(rng, t):
    return {"views": [(f"U{ri(rng, 1, 6):02d}", str(pick(rng, SHOWS))) for _ in range(ri(rng, 10, 16))]}


P852 = P(
    "852", "titles-by-user", "Titles Grouped by User (defaultdict)", "Danh sách phim theo người dùng (defaultdict)", "easy", "W", "titles_by_user",
    [Arg("views", "records", [("user", "TEXT", "user id", "mã người dùng"), ("title", "TEXT", "show watched", "phim đã xem")])],
    _user_views,
    "The recommendation team needs each user's viewing history.",
    "Đội gợi ý nội dung cần lịch sử xem của từng người dùng.",
    ["`{user: [titles in viewing order]}` (repeats kept).", "Users sorted A→Z.", "Use `collections.defaultdict(list)`."],
    ["`{user: [các phim theo thứ tự xem]}` (giữ cả lượt xem lặp).", "Người dùng sắp A→Z.", "Dùng `collections.defaultdict(list)`."],
    "A dict of lists.", "Một dict gồm các list.",
    code("""
        from collections import defaultdict


        def titles_by_user(views):
            history = defaultdict(list)
            for v in views:
                history[v["user"]].append(v["title"])
            return {u: history[u] for u in sorted(history)}
    """),
    [Wrong("unique", "keeps each title once per user (set)", "mỗi phim chỉ giữ một lần cho mỗi người (dùng set)",
           code("""
               def titles_by_user(views):
                   h = {}
                   for v in views:
                       h.setdefault(v["user"], [])
                       if v["title"] not in h[v["user"]]:
                           h[v["user"]].append(v["title"])
                   return {u: h[u] for u in sorted(h)}
           """)),
     Wrong("sorted_titles", "sorts each user's titles A→Z (loses the viewing order)", "sắp phim của mỗi người A→Z (mất thứ tự xem)",
           code("""
               from collections import defaultdict


               def titles_by_user(views):
                   h = defaultdict(list)
                   for v in views:
                       h[v["user"]].append(v["title"])
                   return {u: sorted(h[u]) for u in sorted(h)}
           """))],
    ["`defaultdict(list)` creates an empty list the first time a key is used.", "Append, then build a sorted dict."],
    ["`defaultdict(list)` tự tạo list rỗng lần đầu một khóa được dùng.", "Append, rồi tạo dict đã sắp xếp."],
    tags=["defaultdict"],
)


def _videos(rng, t):
    titles = list(rng.choice(SHOWS, size=ri(rng, 9, 12), replace=False))
    rows = [(tt, ri(rng, 1, 400) * 100) for tt in titles]
    rows[1] = (rows[1][0], rows[0][1])
    return {"videos": rows}


P853 = P(
    "853", "top-videos-with-heapq", "Top 5 Without Sorting Everything (heapq)", "Top 5 mà không sắp xếp toàn bộ (heapq)", "medium", "W", "top_videos",
    [Arg("videos", "records", [("title", "TEXT", "show title", "tên phim"), ("views", "INTEGER", "views this week", "lượt xem tuần này")])],
    _videos,
    "With millions of videos, sorting everything to show 5 is wasteful. `heapq.nlargest` keeps only the best ones.",
    "Với hàng triệu video, sắp xếp toàn bộ chỉ để lấy 5 là lãng phí. `heapq.nlargest` chỉ giữ những video tốt nhất.",
    ["The 5 most viewed videos as `(title, views)`, most viewed first; ties → title A→Z.", "Use `heapq.nlargest`; `sorted` is not allowed."],
    ["5 video nhiều lượt xem nhất dạng `(tên, lượt_xem)`, nhiều nhất trước; bằng nhau → tên A→Z.", "Dùng `heapq.nlargest`; không được dùng `sorted`."],
    "A list of 5 tuples.", "List 5 tuple.",
    code("""
        import heapq


        def top_videos(videos):
            best = heapq.nlargest(5, videos, key=lambda v: (v["views"], [-ord(c) for c in v["title"]]))
            return [(v["title"], v["views"]) for v in best]
    """),
    [Wrong("ties_desc", "key=views only: ties keep heap order, not title A→Z", "key chỉ có views: bằng nhau theo thứ tự heap, không theo tên A→Z",
           code("""
               import heapq


               def top_videos(videos):
                   best = heapq.nlargest(5, videos, key=lambda v: (v["views"], v["title"]))
                   return [(v["title"], v["views"]) for v in best]
           """)),
     Wrong("by_title", "key=title: the 5 last titles alphabetically, not the most viewed", "key=title: lấy 5 tên cuối bảng chữ cái, không phải nhiều lượt xem nhất",
           code("""
               import heapq


               def top_videos(videos):
                   return [(v["title"], v["views"]) for v in heapq.nlargest(5, videos, key=lambda v: v["title"])]
           """))],
    ["`heapq.nlargest(n, items, key=...)` returns the n largest by the key.", "For \"title A→Z\" inside a largest-first key, negate the characters "
     "(or sort the 5 results again with a tuple key)."],
    ["`heapq.nlargest(n, items, key=...)` trả về n phần tử lớn nhất theo khóa.", "Để \"tên A→Z\" trong khóa lấy lớn nhất, đảo dấu các ký tự "
     "(hoặc sắp lại 5 kết quả bằng khóa tuple)."],
    tags=["heapq"],
    required=["call:.nlargest"], forbidden=["call:sorted", "call:.sort"],
)


def _banned(rng, t):
    users = [f"U{i:05d}" for i in range(1, 3001)]
    banned = list(rng.choice(users, size=ri(rng, 200, 400), replace=False))
    views = [str(pick(rng, users)) for _ in range(ri(rng, 2000, 3000))]
    return {"views": [(v,) for v in views], "banned": [(b,) for b in banned]}


P854 = P(
    "854", "fast-membership", "Fast Membership Checks With a Set", "Kiểm tra tồn tại nhanh bằng set", "medium", "R", "clean_view_count",
    [Arg("views", "list", [("user", "TEXT", "user of one view", "người dùng của một lượt xem")]),
     Arg("banned", "list", [("user", "TEXT", "banned (bot) account", "tài khoản bị chặn (bot)")])],
    _banned,
    "Bot accounts inflate view counts. `x in big_list` scans the whole list for every view; a set answers instantly.",
    "Tài khoản bot làm tăng ảo lượt xem. `x in list_lớn` duyệt cả list cho mỗi lượt xem; set trả lời ngay lập tức.",
    ["Return `(clean_views, bot_views)`: views by non-banned users and by banned users.", "Turn `banned` into a `set` before the loop (`set(...)` is required)."],
    ["Trả về `(lượt_sạch, lượt_bot)`: lượt xem của người không bị chặn và của tài khoản bị chặn.", "Đổi `banned` thành `set` trước vòng lặp (bắt buộc dùng `set(...)`)."],
    "A tuple `(int, int)`.", "Một tuple `(int, int)`.",
    code("""
        def clean_view_count(views, banned):
            blocked = set(banned)
            bots = sum(1 for v in views if v in blocked)
            return (len(views) - bots, bots)
    """),
    [Wrong("swapped", "returns (bot_views, clean_views)", "trả về (lượt_bot, lượt_sạch)",
           code("""
               def clean_view_count(views, banned):
                   blocked = set(banned)
                   bots = sum(1 for v in views if v in blocked)
                   return (bots, len(views) - bots)
           """)),
     Wrong("unique_users", "counts distinct users instead of views", "đếm số người dùng khác nhau thay vì lượt xem",
           code("""
               def clean_view_count(views, banned):
                   blocked = set(banned)
                   users = set(views)
                   return (len(users - blocked), len(users & blocked))
           """))],
    ["`set(banned)` once; then `v in blocked` is O(1).", "Count the bot views, subtract from the total."],
    ["`set(banned)` một lần; sau đó `v in blocked` là O(1).", "Đếm lượt bot, lấy tổng trừ đi."],
    tags=["set", "performance", "refactor"],
    required=["call:set"],
    starter=code("""
        def clean_view_count(views, banned):
            bots = 0
            for v in views:
                if v in banned:
                    bots += 1
            return (len(views) - bots, bots)
    """),
)


def _scores(rng, t):
    titles = list(rng.choice(SHOWS, size=ri(rng, 7, 10), replace=False))
    vals = [int(pick(rng, [1200, 1500, 1500, 2100, 900, 2100, 3000]))]
    return {"shows": [(tt, int(pick(rng, [900, 1200, 1500, 2100, 3000]))) for tt in titles]}


P855 = P(
    "855", "dense-rank", "Dense Rank", "Xếp hạng dense rank", "medium", "W", "dense_rank",
    [Arg("shows", "records", [("title", "TEXT", "show title", "tên phim"), ("views", "INTEGER", "views", "lượt xem")])],
    _scores,
    "The chart shows a rank for every show; equal views share a rank, and the next rank follows without gaps (1, 1, 2...).",
    "Bảng xếp hạng hiện thứ hạng cho mọi phim; lượt xem bằng nhau cùng hạng, hạng kế tiếp nối liền không bỏ số (1, 1, 2...).",
    ["Sort by views (high → low), then title A→Z.", "Return `(rank, title, views)` with a dense rank."],
    ["Sắp theo lượt xem (cao → thấp), rồi tên A→Z.", "Trả về `(hạng, tên, lượt_xem)` với dense rank."],
    "A list of tuples.", "List các tuple.",
    code("""
        def dense_rank(shows):
            ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
            result, rank, previous = [], 0, None
            for s in ordered:
                if s["views"] != previous:
                    rank += 1
                    previous = s["views"]
                result.append((rank, s["title"], s["views"]))
            return result
    """),
    [Wrong("row_number", "rank = position (1, 2, 3...) even when views are equal", "hạng = vị trí (1, 2, 3...) kể cả khi lượt xem bằng nhau",
           code("""
               def dense_rank(shows):
                   ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
                   return [(i + 1, s["title"], s["views"]) for i, s in enumerate(ordered)]
           """)),
     Wrong("standard_rank", "standard rank with gaps (1, 1, 3)", "hạng chuẩn có bỏ số (1, 1, 3)",
           code("""
               def dense_rank(shows):
                   ordered = sorted(shows, key=lambda s: (-s["views"], s["title"]))
                   out, rank = [], 0
                   for i, s in enumerate(ordered):
                       if i == 0 or s["views"] != ordered[i - 1]["views"]:
                           rank = i + 1
                       out.append((rank, s["title"], s["views"]))
                   return out
           """))],
    ["Sort with a tuple key.", "Increase the rank only when the views change."],
    ["Sắp bằng khóa tuple.", "Chỉ tăng hạng khi lượt xem thay đổi."],
    tags=["ranking", "sorted"],
)


def _batch_values(rng, t):
    return {"values": [(ri(rng, 1, 120),) for _ in range(ri(rng, 23, 41))], "size": [(int(pick(rng, [5, 8, 10])),)]}


P856 = P(
    "856", "stream-with-a-generator", "Process a Stream With a Generator", "Xử lý dữ liệu dạng luồng bằng generator", "hard", "W", "run_batches",
    [lst("values", "INTEGER", "watch minutes of one session", "số phút xem của một phiên"), scalar("size", "INTEGER", "batch size", "kích thước lô")],
    _batch_values,
    "Logs are too big to load at once. Write a **generator** `batches(values, size)` that yields consecutive lists of at most `size` values.",
    "Log quá lớn để nạp một lần. Hãy viết **generator** `batches(values, size)` lần lượt yield các list liên tiếp tối đa `size` giá trị.",
    ["`list(batches([1, 2, 3, 4, 5], 2))` → `[[1, 2], [3, 4], [5]]`.", "Use `yield` (required).",
     "The grader consumes your generator and records `(batch_size, batch_total)` for each batch."],
    ["`list(batches([1, 2, 3, 4, 5], 2))` → `[[1, 2], [3, 4], [5]]`.", "Dùng `yield` (bắt buộc).",
     "Bài chấm đọc generator của bạn và ghi `(số_phần_tử, tổng)` cho mỗi lô."],
    "Grader result: a list of `(len, sum)` tuples.", "Kết quả bài chấm: list các tuple `(len, sum)`.",
    code("""
        def batches(values, size):
            batch = []
            for v in values:
                batch.append(v)
                if len(batch) == size:
                    yield batch
                    batch = []
            if batch:
                yield batch
    """),
    [Wrong("drops_last", "forgets the last, shorter batch", "quên lô cuối ngắn hơn",
           code("""
               def batches(values, size):
                   batch = []
                   for v in values:
                       batch.append(v)
                       if len(batch) == size:
                           yield batch
                           batch = []
           """)),
     Wrong("overlap", "slides by one value (windows instead of batches)", "trượt từng giá trị một (cửa sổ thay vì lô)",
           code("""
               def batches(values, size):
                   for i in range(0, len(values) - size + 1):
                       yield values[i:i + size]
           """))],
    ["Collect values in a list; `yield` it when it is full and start a new one.", "After the loop, yield what is left (if anything)."],
    ["Gom giá trị vào list; `yield` khi đủ và bắt đầu list mới.", "Sau vòng lặp, yield phần còn lại (nếu có)."],
    tags=["generators", "yield"],
    required=["yield"],
    harness=code("""
        def run_batches(values, size):
            return [(len(b), sum(b)) for b in batches(values, size)]
    """),
    starter="def batches(values, size):\n    # Write a generator with yield\n    return []\n",
    signature="def batches(values, size):\n    ...\n    yield batch",
)


def _events(rng, t):
    rows = []
    for _ in range(ri(rng, 30, 50)):
        rows.append((f"U{ri(rng, 1, 12):02d}", str(pick(rng, SHOWS[:8])), ri(rng, 3, 95), ri(rng, 1, 14)))
    return {"events": rows}


P857 = P(
    "857", "engagement-leaderboard", "Engagement Leaderboard", "Bảng xếp hạng mức độ tương tác", "hard", "C", "engagement",
    [Arg("events", "records", [("user", "TEXT", "user id", "mã người dùng"), ("title", "TEXT", "show watched", "phim đã xem"),
                              ("minutes", "INTEGER", "minutes watched", "số phút xem"), ("day", "INTEGER", "day of the month (1-14)", "ngày trong tháng (1-14)")])],
    _events,
    "The content team's weekly engagement snapshot.",
    "Ảnh chụp mức độ tương tác hằng tuần của đội nội dung.",
    ["`top_titles`: the 3 titles with the most minutes (ties: title A→Z).", "`top_users`: the 3 users with the most minutes (ties: user A→Z).",
     "`returning_pct`: % of users active on 2 or more different days, 1 decimal.", "`avg_minutes_per_user`: total minutes / users, 1 decimal.",
     "Return a dict with these keys in this order."],
    ["`top_titles`: 3 phim có nhiều phút xem nhất (bằng nhau: tên A→Z).", "`top_users`: 3 người dùng có nhiều phút xem nhất (bằng nhau: mã A→Z).",
     "`returning_pct`: % người dùng hoạt động từ 2 ngày khác nhau trở lên, 1 chữ số.", "`avg_minutes_per_user`: tổng phút / số người dùng, 1 chữ số.",
     "Trả về dict với các khóa theo đúng thứ tự."],
    "A dict.", "Một dict.",
    code("""
        from collections import Counter, defaultdict


        def top3(counter):
            return [k for k, _ in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]


        def engagement(events):
            by_title, by_user, days = Counter(), Counter(), defaultdict(set)
            for e in events:
                by_title[e["title"]] += e["minutes"]
                by_user[e["user"]] += e["minutes"]
                days[e["user"]].add(e["day"])
            users = len(by_user)
            return {
                "top_titles": top3(by_title),
                "top_users": top3(by_user),
                "returning_pct": round(100 * sum(1 for d in days.values() if len(d) >= 2) / users, 1),
                "avg_minutes_per_user": round(sum(by_user.values()) / users, 1),
            }
    """),
    [Wrong("views_not_minutes", "ranks titles by number of views instead of minutes", "xếp hạng phim theo số lượt xem thay vì số phút",
           code("""
               from collections import Counter, defaultdict


               def engagement(events):
                   t, u, d = Counter(), Counter(), defaultdict(set)
                   for e in events:
                       t[e["title"]] += 1
                       u[e["user"]] += e["minutes"]
                       d[e["user"]].add(e["day"])
                   top = lambda c: [k for k, _ in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]
                   n = len(u)
                   return {"top_titles": top(t), "top_users": top(u), "returning_pct": round(100 * sum(1 for x in d.values() if len(x) >= 2) / n, 1),
                           "avg_minutes_per_user": round(sum(u.values()) / n, 1)}
           """)),
     Wrong("events_not_days", "returning = users with 2+ events (even on the same day)", "người quay lại = có từ 2 sự kiện (kể cả cùng ngày)",
           code("""
               from collections import Counter


               def engagement(events):
                   t, u, n_ev = Counter(), Counter(), Counter()
                   for e in events:
                       t[e["title"]] += e["minutes"]
                       u[e["user"]] += e["minutes"]
                       n_ev[e["user"]] += 1
                   top = lambda c: [k for k, _ in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:3]]
                   n = len(u)
                   return {"top_titles": top(t), "top_users": top(u), "returning_pct": round(100 * sum(1 for x in n_ev.values() if x >= 2) / n, 1),
                           "avg_minutes_per_user": round(sum(u.values()) / n, 1)}
           """))],
    ["Counters for minutes by title and by user; a defaultdict(set) for the active days.", "A helper picks the top 3 with the tie rule."],
    ["Counter cho số phút theo phim và theo người dùng; defaultdict(set) cho các ngày hoạt động.", "Một hàm phụ chọn top 3 theo quy tắc khi bằng nhau."],
    tags=["counter", "defaultdict", "case"],
)

# ============================================================ Topic 6: files (FoodRun delivery app)

RESTAURANTS = {"R01": ("Pho 24h", "HCM"), "R02": ("Banh Mi Co", "HCM"), "R03": ("Bun Cha Ha", "HN"), "R04": ("Com Tam 79", "HCM"),
               "R05": ("Lau Nuong", "DN"), "R06": ("Che Ngon", "HN")}
DISHES = ["pho bo", "banh mi", "bun cha", "com tam", "tra da", "che thai", "goi cuon"]


def _orders_csv(rng, t, n=(5, 9)):
    lines = ["order_id,restaurant,dish,qty,price"]
    for i in range(1, ri(rng, *n)):
        lines.append(f"F{i:04d},{pick(rng, list(RESTAURANTS))},{pick(rng, DISHES)},{ri(rng, 1, 4)},{ri(rng, 3, 15) * 5000}")
    return "\n".join(lines)


P861 = P(
    "861", "read-a-csv", "Read a CSV Export", "Đọc file CSV xuất từ hệ thống", "easy", "F", "parse_orders",
    [scalar("csv_text", "TEXT", "content of orders.csv (header + rows)", "nội dung file orders.csv (tiêu đề + các dòng)")],
    lambda rng, t: {"csv_text": [(_orders_csv(rng, t),)]},
    "The app exports orders as CSV text. Turn it into a list of dicts with numeric fields as numbers.",
    "App xuất đơn hàng dạng chữ CSV. Hãy biến nó thành list các dict, các trường số phải là số.",
    ["Read with `csv.DictReader(io.StringIO(csv_text))`.", "Convert `qty` and `price` to int (DictReader gives every value as text)."],
    ["Đọc bằng `csv.DictReader(io.StringIO(csv_text))`.", "Chuyển `qty` và `price` thành int (DictReader trả mọi giá trị dạng chữ)."],
    "A list of dicts `{order_id, restaurant, dish, qty, price}`.", "List các dict `{order_id, restaurant, dish, qty, price}`.",
    code("""
        import csv
        import io


        def parse_orders(csv_text):
            rows = []
            for r in csv.DictReader(io.StringIO(csv_text)):
                r["qty"] = int(r["qty"])
                r["price"] = int(r["price"])
                rows.append(r)
            return rows
    """),
    [Wrong("text_numbers", "keeps qty and price as text", "giữ qty và price dạng chữ",
           code("""
               import csv
               import io


               def parse_orders(csv_text):
                   return list(csv.DictReader(io.StringIO(csv_text)))
           """)),
     Wrong("skips_first", "skips the first data row (thinks it is the header)", "bỏ dòng dữ liệu đầu tiên (tưởng là tiêu đề)",
           code("""
               import csv
               import io


               def parse_orders(csv_text):
                   rows = list(csv.DictReader(io.StringIO(csv_text)))[1:]
                   for r in rows:
                       r["qty"], r["price"] = int(r["qty"]), int(r["price"])
                   return rows
           """))],
    ["`io.StringIO(text)` makes the text behave like an open file.", "`csv.DictReader` uses the header line as the keys.", "Convert the numeric fields."],
    ["`io.StringIO(text)` làm chuỗi hoạt động như một file đang mở.", "`csv.DictReader` dùng dòng tiêu đề làm khóa.", "Chuyển kiểu các trường số."],
    tags=["csv", "files"],
    starter=code("""
        import csv
        import io


        def parse_orders(csv_text):
            rows = []
            for r in csv.___(io.StringIO(csv_text)):
                r["qty"] = ___(r["qty"])
                r["price"] = ___(r["price"])
                rows.append(r)
            return rows
    """),
)


def _order_json(rng, t, k=None):
    rid = str(pick(rng, list(RESTAURANTS)))
    items = [{"dish": str(d), "qty": ri(rng, 1, 3), "price": ri(rng, 3, 15) * 5000} for d in rng.choice(DISHES, size=ri(rng, 1, 4), replace=False)]
    return {"order_id": f"F{k or ri(rng, 1, 9999):04d}", "restaurant_id": rid,
            "customer": {"name": str(pick(rng, ["An", "Binh", "Chi"])), "address": {"city": RESTAURANTS[rid][1], "district": f"D{ri(rng, 1, 12)}"}},
            "items": items, "voucher": None if rng.random() < 0.5 else {"code": "FR10", "amount": 10000}}


P862 = P(
    "862", "parse-a-json-order", "Parse a JSON Order", "Đọc đơn hàng dạng JSON", "easy", "W", "order_summary",
    [scalar("json_text", "TEXT", "one order as JSON text (from the app's API)", "một đơn hàng dạng JSON (từ API của app)")],
    lambda rng, t: {"json_text": [(json.dumps(_order_json(rng, t), ensure_ascii=False),)]},
    "The API returns orders as JSON. Read the nested fields you need.",
    "API trả về đơn hàng dạng JSON. Hãy đọc các trường lồng nhau cần dùng.",
    ["`json.loads(json_text)` gives a dict.", "Return `{'order_id', 'city' (customer → address → city), 'items' (number of item lines), "
     "'total' (sum of qty × price minus the voucher amount if there is a voucher)}`."],
    ["`json.loads(json_text)` cho ra một dict.", "Trả về `{'order_id', 'city' (customer → address → city), 'items' (số dòng món), "
     "'total' (tổng qty × price trừ tiền voucher nếu có voucher)}`."],
    "A dict.", "Một dict.",
    code("""
        import json


        def order_summary(json_text):
            order = json.loads(json_text)
            total = sum(i["qty"] * i["price"] for i in order["items"])
            if order["voucher"] is not None:
                total -= order["voucher"]["amount"]
            return {"order_id": order["order_id"], "city": order["customer"]["address"]["city"], "items": len(order["items"]), "total": total}
    """),
    [Wrong("ignores_voucher", "forgets the voucher", "quên trừ voucher",
           code("""
               import json


               def order_summary(json_text):
                   o = json.loads(json_text)
                   return {"order_id": o["order_id"], "city": o["customer"]["address"]["city"], "items": len(o["items"]),
                           "total": sum(i["qty"] * i["price"] for i in o["items"])}
           """)),
     Wrong("items_qty", "items = total quantity instead of item lines", "items = tổng số lượng thay vì số dòng món",
           code("""
               import json


               def order_summary(json_text):
                   o = json.loads(json_text)
                   total = sum(i["qty"] * i["price"] for i in o["items"]) - (o["voucher"]["amount"] if o["voucher"] else 0)
                   return {"order_id": o["order_id"], "city": o["customer"]["address"]["city"], "items": sum(i["qty"] for i in o["items"]),
                           "total": total}
           """))],
    ["Chain keys for nested objects: `order['customer']['address']['city']`.", "JSON `null` becomes `None`."],
    ["Nối các khóa để vào đối tượng lồng: `order['customer']['address']['city']`.", "JSON `null` trở thành `None`."],
    tags=["json"],
)
P862.make = (lambda rng, t: {"json_text": [(json.dumps(dict(_order_json(rng, t), voucher={"code": "FR10", "amount": 10000}) if t == "visible" else _order_json(rng, t), ensure_ascii=False),)]})


def _orders_json_list(rng, t, n=(3, 6)):
    return json.dumps([_order_json(rng, t, k) for k in range(1, ri(rng, *n))], ensure_ascii=False)


P863 = P(
    "863", "flatten-nested-json", "Flatten Nested JSON", "Làm phẳng JSON lồng nhau", "medium", "W", "flatten_orders",
    [scalar("json_text", "TEXT", "a JSON list of orders", "một list đơn hàng dạng JSON")],
    lambda rng, t: {"json_text": [(_orders_json_list(rng, t),)]},
    "A table needs flat columns, not nested objects.",
    "Một bảng cần các cột phẳng, không phải đối tượng lồng nhau.",
    ["One flat dict per order with: `order_id`, `restaurant_id`, `customer_name`, `customer_city`, `customer_district`, `voucher_code` (None if no voucher).",
     "Keep the order of the list."],
    ["Mỗi đơn một dict phẳng gồm: `order_id`, `restaurant_id`, `customer_name`, `customer_city`, `customer_district`, `voucher_code` (None nếu không có voucher).",
     "Giữ đúng thứ tự của list."],
    "A list of flat dicts.", "List các dict phẳng.",
    code("""
        import json


        def flatten_orders(json_text):
            rows = []
            for o in json.loads(json_text):
                c = o["customer"]
                rows.append({
                    "order_id": o["order_id"],
                    "restaurant_id": o["restaurant_id"],
                    "customer_name": c["name"],
                    "customer_city": c["address"]["city"],
                    "customer_district": c["address"]["district"],
                    "voucher_code": o["voucher"]["code"] if o["voucher"] else None,
                })
            return rows
    """),
    [Wrong("voucher_dict", "voucher_code keeps the whole voucher object", "voucher_code giữ cả đối tượng voucher",
           code("""
               import json


               def flatten_orders(json_text):
                   return [{"order_id": o["order_id"], "restaurant_id": o["restaurant_id"], "customer_name": o["customer"]["name"],
                            "customer_city": o["customer"]["address"]["city"], "customer_district": o["customer"]["address"]["district"],
                            "voucher_code": o["voucher"]} for o in json.loads(json_text)]
           """))],
    ["Loop over the parsed list.", "Read each nested field and give it a flat name.", "Guard the optional voucher with a conditional expression."],
    ["Duyệt list đã đọc.", "Đọc từng trường lồng và đặt tên phẳng.", "Xử lý voucher tùy chọn bằng biểu thức điều kiện."],
    tags=["json", "flatten"],
)

P864 = P(
    "864", "explode-line-items", "Explode Order Line Items", "Tách từng sản phẩm của đơn hàng", "medium", "W", "line_items",
    [scalar("json_text", "TEXT", "a JSON list of orders", "một list đơn hàng dạng JSON")],
    lambda rng, t: {"json_text": [(_orders_json_list(rng, t),)]},
    "Dish-level analysis needs one row per item, not per order.",
    "Phân tích theo món cần mỗi món một dòng, không phải mỗi đơn một dòng.",
    ["For each order and each of its items: `(order_id, dish, qty, amount)` with amount = qty × price.", "Orders in list order, items in their order."],
    ["Với mỗi đơn và mỗi món của nó: `(order_id, dish, qty, amount)` với amount = qty × price.", "Đơn theo thứ tự list, món theo thứ tự của nó."],
    "A list of tuples.", "List các tuple.",
    code("""
        import json


        def line_items(json_text):
            return [(o["order_id"], i["dish"], i["qty"], i["qty"] * i["price"]) for o in json.loads(json_text) for i in o["items"]]
    """),
    [Wrong("unit_price", "amount = unit price", "amount = đơn giá",
           code("""
               import json


               def line_items(json_text):
                   return [(o["order_id"], i["dish"], i["qty"], i["price"]) for o in json.loads(json_text) for i in o["items"]]
           """)),
     Wrong("first_item", "keeps only the first item of each order", "chỉ giữ món đầu tiên của mỗi đơn",
           code("""
               import json


               def line_items(json_text):
                   return [(o["order_id"], o["items"][0]["dish"], o["items"][0]["qty"], o["items"][0]["qty"] * o["items"][0]["price"])
                           for o in json.loads(json_text)]
           """))],
    ["Nested loop (or nested comprehension): orders, then items."],
    ["Vòng lặp lồng (hoặc comprehension lồng): đơn, rồi đến món."],
    tags=["json", "nested-comprehension"],
)


def _csv_to_json_make(rng, t):
    return {"csv_text": [(_orders_csv(rng, t, (6, 12)),)]}


P865 = P(
    "865", "csv-to-json", "Convert CSV to JSON", "Chuyển CSV sang JSON", "medium", "W", "to_json",
    [scalar("csv_text", "TEXT", "content of orders.csv", "nội dung file orders.csv")],
    _csv_to_json_make,
    "A partner wants a JSON summary per restaurant.",
    "Một đối tác muốn bản tóm tắt JSON theo từng nhà hàng.",
    ["Group the CSV rows by restaurant: `{restaurant: {'orders': n, 'revenue': sum of qty × price}}`.",
     "Return the JSON **text** produced by `json.dumps(result, sort_keys=True)`."],
    ["Gom các dòng CSV theo nhà hàng: `{nhà_hàng: {'orders': n, 'revenue': tổng qty × price}}`.",
     "Trả về **chuỗi** JSON tạo bởi `json.dumps(result, sort_keys=True)`."],
    "A JSON string.", "Một chuỗi JSON.",
    code("""
        import csv
        import io
        import json


        def to_json(csv_text):
            result = {}
            for r in csv.DictReader(io.StringIO(csv_text)):
                s = result.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
                s["orders"] += 1
                s["revenue"] += int(r["qty"]) * int(r["price"])
            return json.dumps(result, sort_keys=True)
    """),
    [Wrong("returns_dict", "returns the dict, not JSON text", "trả về dict, không phải chuỗi JSON",
           code("""
               import csv
               import io


               def to_json(csv_text):
                   res = {}
                   for r in csv.DictReader(io.StringIO(csv_text)):
                       s = res.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
                       s["orders"] += 1
                       s["revenue"] += int(r["qty"]) * int(r["price"])
                   return res
           """)),
     Wrong("price_only", "revenue adds the price without the quantity", "doanh thu chỉ cộng giá, quên số lượng",
           code("""
               import csv
               import io
               import json


               def to_json(csv_text):
                   res = {}
                   for r in csv.DictReader(io.StringIO(csv_text)):
                       s = res.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
                       s["orders"] += 1
                       s["revenue"] += int(r["price"])
                   return json.dumps(res, sort_keys=True)
           """))],
    ["Read with DictReader, group with `setdefault`.", "`json.dumps(obj, sort_keys=True)` serialises with keys in A→Z order."],
    ["Đọc bằng DictReader, gom nhóm bằng `setdefault`.", "`json.dumps(obj, sort_keys=True)` chuyển thành chuỗi với khóa sắp A→Z."],
    tags=["csv", "json"],
)


def _join_make(rng, t):
    rest = {k: {"name": v[0], "city": v[1]} for k, v in RESTAURANTS.items() if rng.random() < 0.8}
    csv_text = _orders_csv(rng, t, (5, 9))
    return {"orders_csv": [(csv_text,)], "restaurants_json": [(json.dumps(rest, ensure_ascii=False),)]}


P866 = P(
    "866", "join-two-files", "Join Two Files", "Ghép dữ liệu hai file", "hard", "W", "join_files",
    [scalar("orders_csv", "TEXT", "orders.csv content", "nội dung orders.csv"),
     scalar("restaurants_json", "TEXT", "restaurants.json: {id: {name, city}}", "restaurants.json: {id: {name, city}}")],
    _join_make,
    "Orders come from a CSV export, restaurant details from a JSON file. Combine them like a SQL LEFT JOIN.",
    "Đơn hàng đến từ file CSV, thông tin nhà hàng từ file JSON. Hãy ghép chúng như LEFT JOIN trong SQL.",
    ["For each order: `{order_id, restaurant_name, city, amount}` with amount = qty × price.",
     "A restaurant missing from the JSON → name and city `None` (the order is kept)."],
    ["Với mỗi đơn: `{order_id, restaurant_name, city, amount}` với amount = qty × price.",
     "Nhà hàng không có trong JSON → tên và thành phố là `None` (vẫn giữ đơn)."],
    "A list of dicts.", "List các dict.",
    code("""
        import csv
        import io
        import json


        def join_files(orders_csv, restaurants_json):
            restaurants = json.loads(restaurants_json)
            rows = []
            for r in csv.DictReader(io.StringIO(orders_csv)):
                info = restaurants.get(r["restaurant"], {})
                rows.append({"order_id": r["order_id"], "restaurant_name": info.get("name"), "city": info.get("city"),
                             "amount": int(r["qty"]) * int(r["price"])})
            return rows
    """),
    [Wrong("inner_join", "drops orders whose restaurant is missing (inner join)", "bỏ các đơn có nhà hàng không tìm thấy (inner join)",
           code("""
               import csv
               import io
               import json


               def join_files(orders_csv, restaurants_json):
                   rest = json.loads(restaurants_json)
                   return [{"order_id": r["order_id"], "restaurant_name": rest[r["restaurant"]]["name"], "city": rest[r["restaurant"]]["city"],
                            "amount": int(r["qty"]) * int(r["price"])}
                           for r in csv.DictReader(io.StringIO(orders_csv)) if r["restaurant"] in rest]
           """))],
    ["Load the JSON into a dict keyed by restaurant id.", "For each CSV row, `.get(id, {})` then `.get('name')` returns None when missing."],
    ["Nạp JSON thành dict theo mã nhà hàng.", "Với mỗi dòng CSV, `.get(id, {})` rồi `.get('name')` trả về None khi không có."],
    tags=["csv", "json", "join"],
)


def _pages_make(rng, t):
    pages = []
    k = 1
    for p in range(1, 4):
        orders = []
        for _ in range(ri(rng, 3, 6)):
            orders.append({"id": f"F{k:04d}", "created_at": f"2026-03-{ri(rng, 1, 4):02d}T{ri(rng, 8, 22):02d}:{ri(rng, 0, 59):02d}:00",
                           "status": str(pick(rng, ["delivered", "delivered", "cancelled"])), "amount": ri(rng, 4, 40) * 5000})
            k += 1
        pages.append({"page": p, "orders": orders})
    return {"pages_json": [(json.dumps(pages),)]}


P867 = P(
    "867", "daily-export-job", "Daily Export Job", "Job xuất dữ liệu hằng ngày", "hard", "C", "daily_csv",
    [scalar("pages_json", "TEXT", "3 API pages: [{page, orders: [{id, created_at, status, amount}]}]", "3 trang API: [{page, orders: [{id, created_at, status, amount}]}]")],
    _pages_make,
    "Every night a job reads the paginated API and writes a daily CSV for finance.",
    "Mỗi đêm một tác vụ đọc API có phân trang và ghi file CSV theo ngày cho phòng tài chính.",
    ["Combine the orders of every page; keep `status == 'delivered'`.", "Group by date (first 10 characters of `created_at`).",
     "Return the CSV lines as a list: header `'date,orders,revenue'`, then one line per date in date order, e.g. `'2026-03-01,3,215000'`."],
    ["Gộp đơn của mọi trang; giữ `status == 'delivered'`.", "Gom theo ngày (10 ký tự đầu của `created_at`).",
     "Trả về các dòng CSV dạng list: tiêu đề `'date,orders,revenue'`, rồi mỗi ngày một dòng theo thứ tự ngày, ví dụ `'2026-03-01,3,215000'`."],
    "A list of strings (CSV lines).", "List các chuỗi (dòng CSV).",
    code("""
        import json


        def daily_csv(pages_json):
            totals = {}
            for page in json.loads(pages_json):
                for o in page["orders"]:
                    if o["status"] != "delivered":
                        continue
                    day = o["created_at"][:10]
                    count, revenue = totals.get(day, (0, 0))
                    totals[day] = (count + 1, revenue + o["amount"])
            lines = ["date,orders,revenue"]
            for day in sorted(totals):
                lines.append(f"{day},{totals[day][0]},{totals[day][1]}")
            return lines
    """),
    [Wrong("first_page", "reads only the first page", "chỉ đọc trang đầu",
           code("""
               import json


               def daily_csv(pages_json):
                   tot = {}
                   for o in json.loads(pages_json)[0]["orders"]:
                       if o["status"] == "delivered":
                           c, r = tot.get(o["created_at"][:10], (0, 0))
                           tot[o["created_at"][:10]] = (c + 1, r + o["amount"])
                   return ["date,orders,revenue"] + [f"{d},{tot[d][0]},{tot[d][1]}" for d in sorted(tot)]
           """)),
     Wrong("all_status", "counts cancelled orders", "tính cả đơn đã hủy",
           code("""
               import json


               def daily_csv(pages_json):
                   tot = {}
                   for p in json.loads(pages_json):
                       for o in p["orders"]:
                           c, r = tot.get(o["created_at"][:10], (0, 0))
                           tot[o["created_at"][:10]] = (c + 1, r + o["amount"])
                   return ["date,orders,revenue"] + [f"{d},{tot[d][0]},{tot[d][1]}" for d in sorted(tot)]
           """))],
    ["Two loops: pages, then orders.", "Accumulate `(count, revenue)` per date.", "Write the header, then the sorted dates."],
    ["Hai vòng lặp: trang, rồi đơn.", "Cộng dồn `(số_đơn, doanh_thu)` theo ngày.", "Ghi tiêu đề, rồi các ngày đã sắp xếp."],
    tags=["json", "pagination", "case"],
)

# ============================================================ Topic 7: OOP basics (NeoBank)


def _ops(rng, t):
    ops = []
    for _ in range(ri(rng, 6, 10)):
        ops.append((str(pick(rng, ["deposit", "deposit", "withdraw"])), ri(rng, 1, 30) * 100000))
    return {"ops": ops}


ACCOUNT = code("""
    class Account:
        def __init__(self, owner, balance=0):
            self.owner = owner
            self.balance = balance

        def deposit(self, amount):
            self.balance += amount

        def withdraw(self, amount):
            if amount > self.balance:
                return False
            self.balance -= amount
            return True
""")

P871 = P(
    "871", "account-class", "Build an Account Class", "Tạo class Account", "easy", "F", "run_ops",
    [Arg("ops", "records", [("op", "TEXT", "'deposit' or 'withdraw'", "'deposit' hoặc 'withdraw'"), ("amount", "INTEGER", "amount (VND)", "số tiền (VND)")])],
    _ops,
    "Complete the `Account` class: it keeps a balance that deposits increase and withdrawals decrease.",
    "Hoàn thành class `Account`: lưu số dư, gửi tiền thì tăng, rút tiền thì giảm.",
    ["`Account(owner, balance=0)` stores both values as attributes.", "`deposit(amount)` adds to the balance.",
     "`withdraw(amount)` refuses (returns False, balance unchanged) when the amount is larger than the balance; otherwise subtracts and returns True.",
     "The grader replays the operations on one account and records the balance after each one."],
    ["`Account(owner, balance=0)` lưu hai giá trị thành thuộc tính.", "`deposit(amount)` cộng vào số dư.",
     "`withdraw(amount)` từ chối (trả về False, số dư giữ nguyên) khi số tiền lớn hơn số dư; ngược lại trừ đi và trả về True.",
     "Bài chấm chạy lần lượt các thao tác trên một tài khoản và ghi số dư sau mỗi thao tác."],
    "Grader result: a list of balances.", "Kết quả bài chấm: list số dư.",
    ACCOUNT,
    [Wrong("overdraft", "withdraw allows a negative balance", "withdraw cho phép số dư âm",
           code("""
               class Account:
                   def __init__(self, owner, balance=0):
                       self.owner = owner
                       self.balance = balance

                   def deposit(self, amount):
                       self.balance += amount

                   def withdraw(self, amount):
                       self.balance -= amount
                       return True
           """))],
    ["`self.balance` is the account's own balance; methods read and change it.", "Check the amount before subtracting."],
    ["`self.balance` là số dư của chính tài khoản; các phương thức đọc và thay đổi nó.", "Kiểm tra số tiền trước khi trừ."],
    tags=["classes", "methods"],
    harness=code("""
        def run_ops(ops):
            acc = Account("An")
            out = []
            for o in ops:
                if o["op"] == "deposit":
                    acc.deposit(o["amount"])
                else:
                    acc.withdraw(o["amount"])
                out.append(acc.balance)
            return out
    """),
    starter=code("""
        class Account:
            def __init__(self, owner, balance=0):
                self.owner = ___
                self.balance = ___

            def deposit(self, amount):
                self.balance ___ amount

            def withdraw(self, amount):
                if amount > self.___:
                    return False
                self.balance -= amount
                return True
    """),
    signature="class Account:\n    def __init__(self, owner, balance=0): ...\n    def deposit(self, amount): ...\n    def withdraw(self, amount): ...",
)


def _accounts(rng, t):
    return {"accounts": [(str(pick(rng, ["An", "Binh", "Chi", "Dung"])), ri(rng, 0, 900) * 10000 + int(pick(rng, [0, 1_000_000_000]))) for _ in range(ri(rng, 3, 6))]}


P872 = P(
    "872", "nice-repr", "A Readable __repr__", "Biểu diễn dễ đọc với __repr__", "easy", "W", "run_repr",
    [Arg("accounts", "records", [("owner", "TEXT", "owner", "chủ tài khoản"), ("balance", "INTEGER", "balance (VND)", "số dư (VND)")])],
    _accounts,
    "Printing an Account shows `<__main__.Account object at 0x...>`. Give it a readable representation.",
    "In một Account chỉ thấy `<__main__.Account object at 0x...>`. Hãy cho nó cách biểu diễn dễ đọc.",
    ["Write class `Account(owner, balance)` with `__repr__` returning `\"Account(owner='An', balance=1,250,000)\"` "
     "(owner in quotes, balance with commas).", "The grader returns `repr(Account(owner, balance))` for each row."],
    ["Viết class `Account(owner, balance)` có `__repr__` trả về `\"Account(owner='An', balance=1,250,000)\"` "
     "(owner trong dấu nháy, balance có dấu phẩy).", "Bài chấm trả về `repr(Account(owner, balance))` cho từng dòng."],
    "Grader result: a list of strings.", "Kết quả bài chấm: list các chuỗi.",
    code("""
        class Account:
            def __init__(self, owner, balance=0):
                self.owner = owner
                self.balance = balance

            def __repr__(self):
                return f"Account(owner={self.owner!r}, balance={self.balance:,})"
    """),
    [Wrong("no_quotes", "owner without quotes: Account(owner=An, ...)", "owner không có dấu nháy: Account(owner=An, ...)",
           code("""
               class Account:
                   def __init__(self, owner, balance=0):
                       self.owner = owner
                       self.balance = balance

                   def __repr__(self):
                       return f"Account(owner={self.owner}, balance={self.balance:,})"
           """)),
     Wrong("no_commas", "balance without separators", "balance không có dấu phân cách",
           code("""
               class Account:
                   def __init__(self, owner, balance=0):
                       self.owner = owner
                       self.balance = balance

                   def __repr__(self):
                       return f"Account(owner={self.owner!r}, balance={self.balance})"
           """))],
    ["`__repr__` must return a string.", "`{x!r}` inserts `repr(x)` (adds quotes around text); `{x:,}` adds separators."],
    ["`__repr__` phải trả về chuỗi.", "`{x!r}` chèn `repr(x)` (thêm dấu nháy cho chuỗi); `{x:,}` thêm dấu phân cách."],
    tags=["classes", "dunder-methods"],
    harness=code("""
        def run_repr(accounts):
            return [repr(Account(a["owner"], a["balance"])) for a in accounts]
    """),
    signature="class Account:\n    def __init__(self, owner, balance=0): ...\n    def __repr__(self): ...",
)


def _two_accounts(rng, t):
    return {"deposits": [(str(pick(rng, ["A", "B"])), ri(rng, 1, 20) * 100000) for _ in range(ri(rng, 5, 9))]}


P873 = P(
    "873", "fix-the-shared-attribute", "Fix the Shared Transaction History", "Sửa lỗi lịch sử giao dịch dùng chung", "medium", "B", "run_history",
    [Arg("deposits", "records", [("account", "TEXT", "'A' or 'B'", "'A' hoặc 'B'"), ("amount", "INTEGER", "deposit (VND)", "tiền gửi (VND)")])],
    _two_accounts,
    "Each account should keep its own transaction history, but account B shows the deposits of account A.",
    "Mỗi tài khoản phải giữ lịch sử giao dịch riêng, nhưng tài khoản B lại hiện cả tiền gửi của tài khoản A.",
    ["`deposit(amount)` adds to the balance and appends the amount to `self.history`.", "Fix where `history` is created.",
     "The grader returns `(len(A.history), len(B.history), A.balance, B.balance)`."],
    ["`deposit(amount)` cộng vào số dư và thêm số tiền vào `self.history`.", "Sửa chỗ tạo `history`.",
     "Bài chấm trả về `(len(A.history), len(B.history), A.balance, B.balance)`."],
    "Grader result: a tuple.", "Kết quả bài chấm: một tuple.",
    code("""
        class Account:
            def __init__(self, owner):
                self.owner = owner
                self.balance = 0
                self.history = []

            def deposit(self, amount):
                self.balance += amount
                self.history.append(amount)
    """),
    [Wrong("class_attribute", "`history = []` at class level is shared by every account", "`history = []` ở cấp class được dùng chung cho mọi tài khoản",
           code("""
               class Account:
                   history = []

                   def __init__(self, owner):
                       self.owner = owner
                       self.balance = 0

                   def deposit(self, amount):
                       self.balance += amount
                       self.history.append(amount)
           """))],
    ["Attributes set in `__init__` with `self.` belong to one object.", "A mutable value defined in the class body is shared by all objects."],
    ["Thuộc tính gán trong `__init__` bằng `self.` thuộc về một đối tượng.", "Giá trị khả biến khai báo trong thân class được mọi đối tượng dùng chung."],
    tags=["classes", "attributes", "debugging"],
    harness=code("""
        def run_history(deposits):
            accounts = {"A": Account("A"), "B": Account("B")}
            for d in deposits:
                accounts[d["account"]].deposit(d["amount"])
            a, b = accounts["A"], accounts["B"]
            return (len(a.history), len(b.history), a.balance, b.balance)
    """),
    starter=code("""
        class Account:
            history = []

            def __init__(self, owner):
                self.owner = owner
                self.balance = 0

            def deposit(self, amount):
                self.balance += amount
                self.history.append(amount)
    """),
    signature="class Account:\n    def __init__(self, owner): ...\n    def deposit(self, amount): ...",
)


def _cart_ops(rng, t):
    items = {"SIM": 50000, "CARD": 120000, "TOKEN": 300000, "CASE": 80000}
    ops = []
    for _ in range(ri(rng, 6, 10)):
        sku = str(pick(rng, list(items)))
        ops.append((str(pick(rng, ["add", "add", "add", "remove"])), sku, items[sku], ri(rng, 1, 3)))
    return {"ops": ops}


P874 = P(
    "874", "cart-class", "Build a Cart Class", "Tạo class giỏ hàng", "medium", "W", "run_cart",
    [Arg("ops", "records", [("op", "TEXT", "'add' or 'remove'", "'add' hoặc 'remove'"), ("sku", "TEXT", "item code", "mã món"),
                           ("price", "INTEGER", "unit price", "đơn giá"), ("qty", "INTEGER", "quantity", "số lượng")])],
    _cart_ops,
    "The NeoBank shop sells SIMs, cards and tokens. Write a `Cart` class.",
    "Cửa hàng NeoBank bán SIM, thẻ và token. Hãy viết class `Cart`.",
    ["`Cart()` starts empty.", "`add(sku, price, qty)` adds quantity (same sku → quantities add up).",
     "`remove(sku, qty)` lowers the quantity; at 0 or below the item disappears; removing a missing sku does nothing.",
     "`total()` returns the sum of price × qty.", "The grader records `cart.total()` after each operation."],
    ["`Cart()` bắt đầu rỗng.", "`add(sku, price, qty)` thêm số lượng (cùng sku thì cộng dồn).",
     "`remove(sku, qty)` giảm số lượng; về 0 hoặc âm thì món biến mất; xóa sku không có thì không làm gì.",
     "`total()` trả về tổng price × qty.", "Bài chấm ghi `cart.total()` sau mỗi thao tác."],
    "Grader result: a list of totals.", "Kết quả bài chấm: list các tổng tiền.",
    code("""
        class Cart:
            def __init__(self):
                self.items = {}

            def add(self, sku, price, qty):
                current = self.items.get(sku, (price, 0))[1]
                self.items[sku] = (price, current + qty)

            def remove(self, sku, qty):
                if sku not in self.items:
                    return
                price, current = self.items[sku]
                if current - qty <= 0:
                    del self.items[sku]
                else:
                    self.items[sku] = (price, current - qty)

            def total(self):
                return sum(price * qty for price, qty in self.items.values())
    """),
    [Wrong("add_overwrites", "add() replaces the quantity instead of adding", "add() thay thế số lượng thay vì cộng dồn",
           code("""
               class Cart:
                   def __init__(self):
                       self.items = {}

                   def add(self, sku, price, qty):
                       self.items[sku] = (price, qty)

                   def remove(self, sku, qty):
                       if sku in self.items:
                           p, c = self.items[sku]
                           if c - qty <= 0:
                               del self.items[sku]
                           else:
                               self.items[sku] = (p, c - qty)

                   def total(self):
                       return sum(p * q for p, q in self.items.values())
           """)),
     Wrong("remove_all", "remove() deletes the item whatever the quantity", "remove() xóa luôn món bất kể số lượng",
           code("""
               class Cart:
                   def __init__(self):
                       self.items = {}

                   def add(self, sku, price, qty):
                       self.items[sku] = (price, self.items.get(sku, (price, 0))[1] + qty)

                   def remove(self, sku, qty):
                       self.items.pop(sku, None)

                   def total(self):
                       return sum(p * q for p, q in self.items.values())
           """))],
    ["Keep a dict `sku → (price, qty)` in `self.items`.", "Each method changes or reads that dict."],
    ["Giữ một dict `sku → (price, qty)` trong `self.items`.", "Mỗi phương thức thay đổi hoặc đọc dict đó."],
    tags=["classes", "state"],
    harness=code("""
        def run_cart(ops):
            cart = Cart()
            out = []
            for o in ops:
                if o["op"] == "add":
                    cart.add(o["sku"], o["price"], o["qty"])
                else:
                    cart.remove(o["sku"], o["qty"])
                out.append(cart.total())
            return out
    """),
    starter="class Cart:\n    def __init__(self):\n        self.items = {}\n\n    # add(sku, price, qty), remove(sku, qty), total()\n",
    signature="class Cart:\n    def __init__(self): ...\n    def add(self, sku, price, qty): ...\n    def remove(self, sku, qty): ...\n    def total(self): ...",
)


def _savings_ops(rng, t):
    return {"ops": [(str(pick(rng, ["savings", "checking"])), str(pick(rng, ["deposit", "withdraw", "withdraw"])), ri(rng, 1, 20) * 100000) for _ in range(ri(rng, 8, 12))]}


P875 = P(
    "875", "savings-vs-checking", "Savings vs Checking Accounts (Inheritance)", "Tài khoản tiết kiệm và thanh toán (kế thừa)", "medium", "W", "run_two_accounts",
    [Arg("ops", "records", [("account", "TEXT", "'savings' or 'checking'", "'savings' hoặc 'checking'"), ("op", "TEXT", "'deposit' or 'withdraw'", "'deposit' hoặc 'withdraw'"),
                           ("amount", "INTEGER", "amount (VND)", "số tiền (VND)")])],
    _savings_ops,
    "Use inheritance: `SavingsAccount` is an `Account` with stricter withdrawals.",
    "Dùng kế thừa: `SavingsAccount` là một `Account` nhưng rút tiền chặt chẽ hơn.",
    ["`Account` (given below in the starter) refuses withdrawals larger than the balance.",
     "`SavingsAccount(Account)` overrides `withdraw`: at most 2 successful withdrawals, and each one costs a 10,000 đ fee "
     "(the amount + fee must fit in the balance). A refused withdrawal returns False.",
     "Both start at 2,000,000 đ. The grader records the two balances after each operation."],
    ["`Account` (có sẵn trong code mẫu) từ chối rút số tiền lớn hơn số dư.",
     "`SavingsAccount(Account)` ghi đè `withdraw`: tối đa 2 lần rút thành công, mỗi lần mất phí 10.000 đ "
     "(số tiền + phí phải nằm trong số dư). Lần rút bị từ chối trả về False.",
     "Cả hai bắt đầu với 2.000.000 đ. Bài chấm ghi hai số dư sau mỗi thao tác."],
    "Grader result: a list of `(savings, checking)` tuples.", "Kết quả bài chấm: list các tuple `(tiết_kiệm, thanh_toán)`.",
    ACCOUNT + "\n\n" + code("""
        class SavingsAccount(Account):
            FEE = 10_000
            MAX_WITHDRAWALS = 2

            def __init__(self, owner, balance=0):
                super().__init__(owner, balance)
                self.withdrawals = 0

            def withdraw(self, amount):
                if self.withdrawals >= self.MAX_WITHDRAWALS or amount + self.FEE > self.balance:
                    return False
                self.balance -= amount + self.FEE
                self.withdrawals += 1
                return True
    """),
    [Wrong("no_fee", "forgets the fee", "quên tính phí",
           ACCOUNT + "\n\n" + code("""
               class SavingsAccount(Account):
                   def __init__(self, owner, balance=0):
                       super().__init__(owner, balance)
                       self.withdrawals = 0

                   def withdraw(self, amount):
                       if self.withdrawals >= 2 or amount > self.balance:
                           return False
                       self.balance -= amount
                       self.withdrawals += 1
                       return True
           """)),
     Wrong("counts_refused", "counts refused withdrawals towards the limit", "tính cả lần rút bị từ chối vào giới hạn",
           ACCOUNT + "\n\n" + code("""
               class SavingsAccount(Account):
                   def __init__(self, owner, balance=0):
                       super().__init__(owner, balance)
                       self.withdrawals = 0

                   def withdraw(self, amount):
                       self.withdrawals += 1
                       if self.withdrawals > 2 or amount + 10_000 > self.balance:
                           return False
                       self.balance -= amount + 10_000
                       return True
           """))],
    ["`class SavingsAccount(Account):` inherits everything; define only what changes.", "`super().__init__(...)` runs the parent's constructor first."],
    ["`class SavingsAccount(Account):` kế thừa mọi thứ; chỉ định nghĩa phần thay đổi.", "`super().__init__(...)` chạy hàm khởi tạo của class cha trước."],
    tags=["inheritance", "classes"],
    harness=code("""
        def run_two_accounts(ops):
            accs = {"savings": SavingsAccount("An", 2_000_000), "checking": Account("An", 2_000_000)}
            out = []
            for o in ops:
                acc = accs[o["account"]]
                if o["op"] == "deposit":
                    acc.deposit(o["amount"])
                else:
                    acc.withdraw(o["amount"])
                out.append((accs["savings"].balance, accs["checking"].balance))
            return out
    """),
    starter=ACCOUNT + "\n\nclass SavingsAccount(Account):\n    # Override __init__ and withdraw\n    pass\n",
    signature="class SavingsAccount(Account):\n    def __init__(self, owner, balance=0): ...\n    def withdraw(self, amount): ...",
)


def _txn_rows(rng, t):
    rows = [(f"TX{ri(rng, 100, 999)}", f"2026-03-{ri(rng, 1, 9):02d}", ri(rng, 1, 50) * 10000) for _ in range(ri(rng, 6, 9))]
    rows[1] = (rows[1][0], rows[0][1], rows[1][2])
    return {"txns": rows}


P876 = P(
    "876", "comparable-transactions", "Comparable Transactions With dataclass", "So sánh giao dịch bằng dataclass", "medium", "W", "run_sort",
    [Arg("txns", "records", [("txn_id", "TEXT", "transaction id", "mã giao dịch"), ("date", "TEXT", "ISO date", "ngày ISO"), ("amount", "INTEGER", "amount", "số tiền")])],
    _txn_rows,
    "Define a `Transaction` dataclass that sorts by date, then by amount (largest first on the same date).",
    "Định nghĩa dataclass `Transaction` sắp theo ngày, rồi theo số tiền (lớn trước nếu cùng ngày).",
    ["`Transaction(txn_id, date, amount)` with `@dataclass(order=True)`.", "Hint: an extra first field `sort_key` with `field(init=False, repr=False)` set in `__post_init__` "
     "to `(date, -amount)`, and `compare=False` on the other fields.", "The grader sorts `Transaction` objects and returns their ids."],
    ["`Transaction(txn_id, date, amount)` với `@dataclass(order=True)`.", "Gợi ý: thêm trường đầu tiên `sort_key` với `field(init=False, repr=False)` gán trong `__post_init__` "
     "bằng `(date, -amount)`, và `compare=False` cho các trường còn lại.", "Bài chấm sắp các đối tượng `Transaction` và trả về mã của chúng."],
    "Grader result: a list of ids.", "Kết quả bài chấm: list các mã.",
    code("""
        from dataclasses import dataclass, field


        @dataclass(order=True)
        class Transaction:
            sort_key: tuple = field(init=False, repr=False)
            txn_id: str = field(compare=False)
            date: str = field(compare=False)
            amount: int = field(compare=False)

            def __post_init__(self):
                self.sort_key = (self.date, -self.amount)
    """),
    [Wrong("field_order", "order=True without a sort key compares txn_id first", "order=True không có khóa sắp xếp thì so sánh txn_id trước",
           code("""
               from dataclasses import dataclass


               @dataclass(order=True)
               class Transaction:
                   txn_id: str
                   date: str
                   amount: int
           """)),
     Wrong("amount_asc", "sort key (date, amount): smallest first on the same date", "khóa sắp (date, amount): cùng ngày thì nhỏ trước",
           code("""
               from dataclasses import dataclass, field


               @dataclass(order=True)
               class Transaction:
                   sort_key: tuple = field(init=False, repr=False)
                   txn_id: str = field(compare=False)
                   date: str = field(compare=False)
                   amount: int = field(compare=False)

                   def __post_init__(self):
                       self.sort_key = (self.date, self.amount)
           """))],
    ["`order=True` compares the fields in declaration order.", "Put a computed `sort_key` first and exclude the others from comparison."],
    ["`order=True` so sánh các trường theo thứ tự khai báo.", "Đặt `sort_key` tính sẵn lên đầu và loại các trường khác khỏi phép so sánh."],
    tags=["dataclass", "sorting"],
    required=["class"],
    harness=code("""
        def run_sort(txns):
            items = [Transaction(t["txn_id"], t["date"], t["amount"]) for t in txns]
            return [x.txn_id for x in sorted(items)]
    """),
    starter="from dataclasses import dataclass, field\n\n\n@dataclass(order=True)\nclass Transaction:\n    txn_id: str\n    date: str\n    amount: int\n",
    signature="@dataclass(order=True)\nclass Transaction:\n    ...",
)


def _bank_ops(rng, t):
    names = ["An", "Binh", "Chi"]
    ops = [("open", n, None, ri(rng, 5, 30) * 100000) for n in names]
    for _ in range(ri(rng, 6, 10)):
        a, b = rng.choice(names, size=2, replace=False)
        ops.append((str(pick(rng, ["transfer", "transfer", "deposit"])), str(a), str(b), ri(rng, 1, 25) * 100000))
    ops.append(("transfer", "An", "Zoe", 100000))
    return {"ops": ops}


P877 = P(
    "877", "mini-bank", "Mini Bank", "Mô phỏng ngân hàng thu nhỏ", "hard", "C", "run_bank",
    [Arg("ops", "records", [("op", "TEXT", "'open', 'deposit' or 'transfer'", "'open', 'deposit' hoặc 'transfer'"), ("a", "TEXT", "account (sender)", "tài khoản (người gửi)"),
                           ("b", "TEXT", "receiver (transfer only)", "người nhận (chỉ khi chuyển khoản)"), ("amount", "INTEGER", "amount", "số tiền")])],
    _bank_ops,
    "Write a `Bank` class that manages accounts and transfers, and refuses invalid transfers.",
    "Viết class `Bank` quản lý tài khoản và chuyển khoản, đồng thời từ chối giao dịch không hợp lệ.",
    ["`open(name, amount)` creates an account with that balance.", "`deposit(name, amount)` adds money.",
     "`transfer(a, b, amount)` moves money and returns `'ok'`; it returns `'unknown_account'` if a or b does not exist, "
     "`'insufficient'` if a's balance is too small (nothing changes then).", "`balances()` returns `{name: balance}` sorted by name.",
     "The grader records each operation's result (`'ok'` for open / deposit) and finally `balances()`."],
    ["`open(name, amount)` tạo tài khoản với số dư đó.", "`deposit(name, amount)` nạp thêm tiền.",
     "`transfer(a, b, amount)` chuyển tiền và trả về `'ok'`; trả về `'unknown_account'` nếu a hoặc b không tồn tại, "
     "`'insufficient'` nếu số dư của a không đủ (khi đó không có gì thay đổi).", "`balances()` trả về `{tên: số_dư}` sắp theo tên.",
     "Bài chấm ghi kết quả từng thao tác (`'ok'` cho open / deposit) và cuối cùng là `balances()`."],
    "Grader result: `{'results': [...], 'balances': {...}}`.", "Kết quả bài chấm: `{'results': [...], 'balances': {...}}`.",
    code("""
        class Bank:
            def __init__(self):
                self.accounts = {}

            def open(self, name, amount):
                self.accounts[name] = amount
                return "ok"

            def deposit(self, name, amount):
                self.accounts[name] += amount
                return "ok"

            def transfer(self, a, b, amount):
                if a not in self.accounts or b not in self.accounts:
                    return "unknown_account"
                if self.accounts[a] < amount:
                    return "insufficient"
                self.accounts[a] -= amount
                self.accounts[b] += amount
                return "ok"

            def balances(self):
                return {n: self.accounts[n] for n in sorted(self.accounts)}
    """),
    [Wrong("partial_transfer", "takes the money from a even when b does not exist", "trừ tiền của a kể cả khi b không tồn tại",
           code("""
               class Bank:
                   def __init__(self):
                       self.accounts = {}

                   def open(self, name, amount):
                       self.accounts[name] = amount
                       return "ok"

                   def deposit(self, name, amount):
                       self.accounts[name] += amount
                       return "ok"

                   def transfer(self, a, b, amount):
                       if a not in self.accounts:
                           return "unknown_account"
                       if self.accounts[a] < amount:
                           return "insufficient"
                       self.accounts[a] -= amount
                       if b not in self.accounts:
                           return "unknown_account"
                       self.accounts[b] += amount
                       return "ok"

                   def balances(self):
                       return {n: self.accounts[n] for n in sorted(self.accounts)}
           """)),
     Wrong("overdraft", "allows transfers larger than the balance", "cho phép chuyển nhiều hơn số dư",
           code("""
               class Bank:
                   def __init__(self):
                       self.accounts = {}

                   def open(self, name, amount):
                       self.accounts[name] = amount
                       return "ok"

                   def deposit(self, name, amount):
                       self.accounts[name] += amount
                       return "ok"

                   def transfer(self, a, b, amount):
                       if a not in self.accounts or b not in self.accounts:
                           return "unknown_account"
                       self.accounts[a] -= amount
                       self.accounts[b] += amount
                       return "ok"

                   def balances(self):
                       return {n: self.accounts[n] for n in sorted(self.accounts)}
           """))],
    ["Store balances in a dict on the object.", "Validate everything before changing anything (no half-done transfer)."],
    ["Lưu số dư trong một dict của đối tượng.", "Kiểm tra mọi thứ trước khi thay đổi bất cứ gì (không có chuyển khoản làm dở)."],
    tags=["classes", "validation", "case"],
    harness=code("""
        def run_bank(ops):
            bank = Bank()
            results = []
            for o in ops:
                if o["op"] == "open":
                    results.append(bank.open(o["a"], o["amount"]))
                elif o["op"] == "deposit":
                    results.append(bank.deposit(o["a"], o["amount"]))
                else:
                    results.append(bank.transfer(o["a"], o["b"], o["amount"]))
            return {"results": results, "balances": bank.balances()}
    """),
    starter="class Bank:\n    def __init__(self):\n        self.accounts = {}\n\n    # open, deposit, transfer, balances\n",
    signature="class Bank:\n    def open(self, name, amount): ...\n    def deposit(self, name, amount): ...\n    def transfer(self, a, b, amount): ...\n    def balances(self): ...",
)

# ============================================================ Topic 8: NumPy & pipeline (GreenBasket cold chain)


def _temps(rng, t, n=(20, 40), missing=False):
    vals = [round(float(rng.normal(5, 2.2)), 1) for _ in range(ri(rng, *n))]
    if missing:
        for _ in range(ri(rng, 2, 5)):
            vals[ri(rng, 0, len(vals) - 1)] = None
    return [(v,) for v in vals]


def _temp_arg(desc_en="temperature reading (°C)", desc_vi="nhiệt độ đo được (°C)"):
    return Arg("temps", "array", [("temp", "NUMERIC", desc_en, desc_vi)])


P881 = P(
    "881", "array-basics", "NumPy Array Basics", "Cơ bản về mảng NumPy", "easy", "F", "temp_stats",
    [_temp_arg()], lambda rng, t: {"temps": _temps(rng, t)},
    "A fridge sensor sends readings as a NumPy array. Summarise them with array methods.",
    "Cảm biến tủ lạnh gửi số đo dạng mảng NumPy. Hãy tóm tắt bằng các phương thức của mảng.",
    ["Return `(count, mean, min, max)` with mean rounded to 2 decimals.", "Use `.size`, `.mean()`, `.min()`, `.max()`."],
    ["Trả về `(số_lượng, trung_bình, nhỏ_nhất, lớn_nhất)` với trung bình làm tròn 2 chữ số.", "Dùng `.size`, `.mean()`, `.min()`, `.max()`."],
    "A tuple.", "Một tuple.",
    code("""
        def temp_stats(temps):
            return (int(temps.size), round(float(temps.mean()), 2), float(temps.min()), float(temps.max()))
    """),
    [Wrong("median", "uses the median instead of the mean", "dùng trung vị thay vì trung bình",
           code("""
               import numpy as np


               def temp_stats(temps):
                   return (int(temps.size), round(float(np.median(temps)), 2), float(temps.min()), float(temps.max()))
           """))],
    ["Arrays have methods for common statistics.", "Convert NumPy numbers with `float()` / `int()` for a clean result."],
    ["Mảng có sẵn phương thức cho các thống kê thông dụng.", "Chuyển số NumPy bằng `float()` / `int()` để kết quả gọn."],
    tags=["numpy"],
    starter=code("""
        def temp_stats(temps):
            return (int(temps.___), round(float(temps.___()), 2), float(temps.min()), float(temps.___()))
    """),
)

P882 = P(
    "882", "vectorize-the-loop", "Vectorize the Loop", "Vector hóa vòng lặp", "easy", "R", "to_fahrenheit",
    [_temp_arg()], lambda rng, t: {"temps": _temps(rng, t)},
    "The starter converts readings one by one in a loop. NumPy can do it on the whole array at once.",
    "Code mẫu đổi từng số đo trong vòng lặp. NumPy làm được trên cả mảng cùng lúc.",
    ["°F = °C × 9 / 5 + 32, rounded to 1 decimal (`np.round`).", "Return a list (`.tolist()`).", "`for` loops (and comprehensions) are not allowed."],
    ["°F = °C × 9 / 5 + 32, làm tròn 1 chữ số (`np.round`).", "Trả về list (`.tolist()`).", "Không được dùng vòng lặp `for` (và comprehension)."],
    "A list of floats.", "List các số thực.",
    code("""
        import numpy as np


        def to_fahrenheit(temps):
            return np.round(temps * 9 / 5 + 32, 1).tolist()
    """),
    [Wrong("formula", "uses × 5 / 9 (the inverse conversion)", "dùng × 5 / 9 (phép đổi ngược)",
           code("""
               import numpy as np


               def to_fahrenheit(temps):
                   return np.round(temps * 5 / 9 + 32, 1).tolist()
           """))],
    ["Arithmetic on an array applies to every element.", "`np.round(arr, 1)` rounds every element."],
    ["Phép tính trên mảng áp dụng cho mọi phần tử.", "`np.round(arr, 1)` làm tròn mọi phần tử."],
    tags=["numpy", "vectorization", "refactor"],
    forbidden=["for", "comprehension", "generator"],
    starter=code("""
        def to_fahrenheit(temps):
            result = []
            for c in temps:
                result.append(round(c * 9 / 5 + 32, 1))
            return result
    """),
)

P883 = P(
    "883", "boolean-mask", "Filter With a Boolean Mask", "Lọc dữ liệu bằng boolean mask", "easy", "W", "out_of_range",
    [_temp_arg()], lambda rng, t: {"temps": _temps(rng, t)},
    "Vaccines and fresh food must stay between 2 °C and 8 °C.",
    "Vắc-xin và thực phẩm tươi phải giữ trong khoảng 2 °C đến 8 °C.",
    ["Readings < 2 or > 8 are out of range (2 and 8 are fine).", "Return `(count_out, pct_out)` with the percentage rounded to 1 decimal.",
     "Use a boolean mask: `(temps < 2) | (temps > 8)`."],
    ["Số đo < 2 hoặc > 8 là ngoài khoảng (2 và 8 vẫn được).", "Trả về `(số_lần_ngoài, phần_trăm_ngoài)` với phần trăm làm tròn 1 chữ số.",
     "Dùng mặt nạ boolean: `(temps < 2) | (temps > 8)`."],
    "A tuple `(int, float)`.", "Một tuple `(int, float)`.",
    code("""
        def out_of_range(temps):
            mask = (temps < 2) | (temps > 8)
            count = int(mask.sum())
            return (count, round(100 * count / temps.size, 1))
    """),
    [Wrong("and_mask", "uses & instead of |: no reading is below 2 and above 8", "dùng & thay vì |: không số đo nào vừa dưới 2 vừa trên 8",
           code("""
               def out_of_range(temps):
                   m = (temps < 2) & (temps > 8)
                   return (int(m.sum()), round(100 * int(m.sum()) / temps.size, 1))
           """)),
     Wrong("inclusive", "uses <= 2 / >= 8", "dùng <= 2 / >= 8",
           code("""
               def out_of_range(temps):
                   m = (temps <= 2) | (temps >= 8)
                   return (int(m.sum()), round(100 * int(m.sum()) / temps.size, 1))
           """))],
    ["Comparisons on arrays give boolean arrays.", "Combine with `|` (or) / `&` (and), with parentheses.", "`mask.sum()` counts the True values."],
    ["So sánh trên mảng cho mảng boolean.", "Kết hợp bằng `|` (hoặc) / `&` (và), có dấu ngoặc.", "`mask.sum()` đếm số giá trị True."],
    tags=["numpy", "boolean-mask"],
)

P884 = P(
    "884", "np-where-labels", "Labels With np.where", "Gắn nhãn bằng np.where", "medium", "W", "temp_labels",
    [_temp_arg()], lambda rng, t: {"temps": _temps(rng, t)},
    "The dashboard colours every reading.",
    "Dashboard tô màu cho từng số đo.",
    ["`'alert'` below 0 or above 10, `'warning'` outside 2-8 (but not alert), `'ok'` otherwise.", "Use nested `np.where` (or `np.select`); return a list."],
    ["`'alert'` dưới 0 hoặc trên 10, `'warning'` ngoài 2-8 (nhưng không phải alert), còn lại `'ok'`.", "Dùng `np.where` lồng nhau (hoặc `np.select`); trả về list."],
    "A list of labels.", "List các nhãn.",
    code("""
        import numpy as np


        def temp_labels(temps):
            alert = (temps < 0) | (temps > 10)
            warning = (temps < 2) | (temps > 8)
            return np.where(alert, "alert", np.where(warning, "warning", "ok")).tolist()
    """),
    [Wrong("order", "checks warning before alert: alerts are labelled warning", "kiểm warning trước alert: các alert bị gắn nhãn warning",
           code("""
               import numpy as np


               def temp_labels(temps):
                   warning = (temps < 2) | (temps > 8)
                   alert = (temps < 0) | (temps > 10)
                   return np.where(warning, "warning", np.where(alert, "alert", "ok")).tolist()
           """))],
    ["`np.where(cond, a, b)` picks a where cond is True, else b.", "Nest them from the most severe label."],
    ["`np.where(đk, a, b)` lấy a ở chỗ đk đúng, ngược lại lấy b.", "Lồng chúng bắt đầu từ nhãn nghiêm trọng nhất."],
    tags=["numpy", "np-where"],
)


def _grid(rng, t):
    n = ri(rng, 4, 6)
    return {"grid": [tuple(round(float(rng.normal(5 + w * 0.6, 1.5)), 1) for _ in range(6)) for w in range(n)]}


P885 = P(
    "885", "aggregate-by-axis", "Aggregate Along an Axis", "Tổng hợp theo trục (axis)", "medium", "W", "warehouse_means",
    [Arg("grid", "matrix", [(f"h{h}", "NUMERIC", f"reading at hour {h}", f"số đo lúc {h} giờ") for h in (0, 4, 8, 12, 16, 20)])],
    _grid,
    "A matrix: one row per warehouse, one column per reading time.",
    "Một ma trận: mỗi dòng là một kho, mỗi cột là một thời điểm đo.",
    ["Return `{'by_warehouse': [...], 'by_hour': [...]}`: means of each row and of each column, rounded to 2 decimals.", "Use `.mean(axis=...)`."],
    ["Trả về `{'by_warehouse': [...], 'by_hour': [...]}`: trung bình mỗi dòng và mỗi cột, làm tròn 2 chữ số.", "Dùng `.mean(axis=...)`."],
    "A dict of two lists.", "Một dict gồm hai list.",
    code("""
        import numpy as np


        def warehouse_means(grid):
            return {"by_warehouse": np.round(grid.mean(axis=1), 2).tolist(), "by_hour": np.round(grid.mean(axis=0), 2).tolist()}
    """),
    [Wrong("axes_swapped", "axis=0 and axis=1 swapped", "đảo axis=0 và axis=1",
           code("""
               import numpy as np


               def warehouse_means(grid):
                   return {"by_warehouse": np.round(grid.mean(axis=0), 2).tolist(), "by_hour": np.round(grid.mean(axis=1), 2).tolist()}
           """))],
    ["`axis=1` collapses the columns (one value per row); `axis=0` collapses the rows (one value per column)."],
    ["`axis=1` gộp theo cột (mỗi dòng một giá trị); `axis=0` gộp theo dòng (mỗi cột một giá trị)."],
    tags=["numpy", "axis"],
)

P886 = P(
    "886", "handle-nan", "Handle Missing Readings (NaN)", "Xử lý số đo bị thiếu (NaN)", "medium", "B", "nan_summary",
    [_temp_arg("temperature reading (°C), empty when the sensor was offline", "nhiệt độ (°C), trống khi cảm biến mất kết nối")],
    lambda rng, t: {"temps": _temps(rng, t, missing=True)},
    "When the sensor goes offline, readings are missing (NaN). The summary now shows `nan` everywhere.",
    "Khi cảm biến mất kết nối, số đo bị thiếu (NaN). Bản tóm tắt giờ hiện `nan` ở mọi nơi.",
    ["Return `{'missing': n, 'mean': x, 'max': y}` ignoring NaN; mean rounded to 2 decimals.", "Fix the starter with `np.isnan`, `np.nanmean`, `np.nanmax`."],
    ["Trả về `{'missing': n, 'mean': x, 'max': y}` bỏ qua NaN; trung bình làm tròn 2 chữ số.", "Sửa code mẫu bằng `np.isnan`, `np.nanmean`, `np.nanmax`."],
    "A dict.", "Một dict.",
    code("""
        import numpy as np


        def nan_summary(temps):
            return {"missing": int(np.isnan(temps).sum()), "mean": round(float(np.nanmean(temps)), 2), "max": float(np.nanmax(temps))}
    """),
    [Wrong("zero_fill", "replaces NaN with 0 before averaging (pulls the mean down)", "thay NaN bằng 0 trước khi tính trung bình (kéo trung bình xuống)",
           code("""
               import numpy as np


               def nan_summary(temps):
                   filled = np.nan_to_num(temps, nan=0.0)
                   return {"missing": int(np.isnan(temps).sum()), "mean": round(float(filled.mean()), 2), "max": float(filled.max())}
           """))],
    ["Any calculation with NaN gives NaN.", "`np.nan...` functions skip NaN; `np.isnan` finds them."],
    ["Mọi phép tính có NaN đều ra NaN.", "Các hàm `np.nan...` bỏ qua NaN; `np.isnan` tìm ra chúng."],
    tags=["numpy", "nan", "debugging"],
    starter=code("""
        import numpy as np


        def nan_summary(temps):
            return {"missing": 0, "mean": round(float(temps.mean()), 2), "max": float(temps.max())}
    """),
)


def _sensors(rng, t):
    rows = []
    for w in ["WH-A", "WH-B", "WH-C", "WH-D"][: ri(rng, 3, 4)]:
        drift = float(pick(rng, [0, 0, 2.5, -2.5]))
        for h in range(ri(rng, 10, 14)):
            v = round(float(rng.normal(5 + drift, 1.6)), 1)
            if rng.random() < 0.08:
                v = None
            rows.append((w, h, v))
    rng.shuffle(rows)
    return {"readings": rows}


P887 = P(
    "887", "cold-chain-pipeline", "Cold-Chain Data Pipeline", "Pipeline dữ liệu chuỗi lạnh", "hard", "C", "cold_chain_report",
    [Arg("readings", "records", [("warehouse", "TEXT", "warehouse code", "mã kho"), ("hour", "INTEGER", "hour of the reading", "giờ đo"),
                                ("temp", "NUMERIC", "temperature (°C), empty if missing", "nhiệt độ (°C), trống nếu thiếu")])],
    _sensors,
    "End-to-end: raw sensor readings → clean → per-warehouse KPIs. Next course you will redo it in pandas.",
    "Trọn quy trình: số đo thô → làm sạch → KPI theo kho. Ở khóa sau bạn sẽ làm lại bằng pandas.",
    ["Group the readings by warehouse (any order in the input).",
     "Per warehouse: `readings` (rows), `missing` (empty temps), `mean` (of available temps, 2 decimals), `max`, "
     "`alerts` (available temps outside 2-8), `status` = `'CHECK'` if alerts > 2 or missing > 1, else `'OK'`.",
     "Return a list of dicts sorted by warehouse, keys in this order: warehouse, readings, missing, mean, max, alerts, status."],
    ["Gom số đo theo kho (thứ tự đầu vào bất kỳ).",
     "Mỗi kho: `readings` (số dòng), `missing` (nhiệt độ trống), `mean` (trên các số đo có giá trị, 2 chữ số), `max`, "
     "`alerts` (số đo có giá trị nằm ngoài 2-8), `status` = `'CHECK'` nếu alerts > 2 hoặc missing > 1, ngược lại `'OK'`.",
     "Trả về list các dict sắp theo kho, khóa theo thứ tự: warehouse, readings, missing, mean, max, alerts, status."],
    "A list of dicts.", "List các dict.",
    code("""
        import numpy as np


        def cold_chain_report(readings):
            groups = {}
            for r in readings:
                groups.setdefault(r["warehouse"], []).append(np.nan if r["temp"] is None else r["temp"])
            report = []
            for w in sorted(groups):
                arr = np.array(groups[w], dtype=float)
                missing = int(np.isnan(arr).sum())
                ok = arr[~np.isnan(arr)]
                alerts = int(((ok < 2) | (ok > 8)).sum())
                report.append({
                    "warehouse": w,
                    "readings": int(arr.size),
                    "missing": missing,
                    "mean": round(float(ok.mean()), 2),
                    "max": float(ok.max()),
                    "alerts": alerts,
                    "status": "CHECK" if alerts > 2 or missing > 1 else "OK",
                })
            return report
    """),
    [Wrong("status_and", "status uses `and` instead of `or`", "status dùng `and` thay vì `or`",
           code("""
               import numpy as np


               def cold_chain_report(readings):
                   g = {}
                   for r in readings:
                       g.setdefault(r["warehouse"], []).append(np.nan if r["temp"] is None else r["temp"])
                   out = []
                   for w in sorted(g):
                       a = np.array(g[w], dtype=float)
                       miss = int(np.isnan(a).sum())
                       ok = a[~np.isnan(a)]
                       al = int(((ok < 2) | (ok > 8)).sum())
                       out.append({"warehouse": w, "readings": int(a.size), "missing": miss, "mean": round(float(ok.mean()), 2),
                                   "max": float(ok.max()), "alerts": al, "status": "CHECK" if al > 2 and miss > 1 else "OK"})
                   return out
           """)),
     Wrong("nan_as_zero", "treats missing readings as 0 °C (they become alerts and lower the mean)", "coi số đo thiếu là 0 °C (thành alert và kéo trung bình xuống)",
           code("""
               import numpy as np


               def cold_chain_report(readings):
                   g = {}
                   for r in readings:
                       g.setdefault(r["warehouse"], []).append(0.0 if r["temp"] is None else r["temp"])
                   out = []
                   for w in sorted(g):
                       a = np.array(g[w], dtype=float)
                       miss = sum(1 for r in readings if r["warehouse"] == w and r["temp"] is None)
                       al = int(((a < 2) | (a > 8)).sum())
                       out.append({"warehouse": w, "readings": int(a.size), "missing": miss, "mean": round(float(a.mean()), 2),
                                   "max": float(a.max()), "alerts": al, "status": "CHECK" if al > 2 or miss > 1 else "OK"})
                   return out
           """))],
    ["Group into lists per warehouse (NaN for missing).", "Turn each list into an array; separate available values with `~np.isnan(arr)`.",
     "Compute the KPIs with array methods and masks."],
    ["Gom thành list theo kho (NaN cho số đo thiếu).", "Đổi mỗi list thành mảng; tách giá trị có sẵn bằng `~np.isnan(arr)`.",
     "Tính KPI bằng phương thức mảng và mặt nạ."],
    tags=["numpy", "pipeline", "case"],
    order_matters=True,
)

TOPIC_PROBLEMS = {
    T5: [P851, P852, P853, P854, P855, P856, P857],
    T6: [P861, P862, P863, P864, P865, P866, P867],
    T7: [P871, P872, P873, P874, P875, P876, P877],
    T8: [P881, P882, P883, P884, P885, P886, P887],
}
