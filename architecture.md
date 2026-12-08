# Architecture — LYDATA: web luyện tập SQL/Excel/Python có chấm tự động

> Tài liệu kiến trúc bắt buộc. Mọi code (web, api, worker, sandbox, scripts) phải bám theo đúng path, tên module và contract ở đây. Muốn lệch khỏi tài liệu → sửa tài liệu này trước (PR riêng), rồi mới code.
> Quyết định gốc: xem `claude/decisions.md` trong Project. Bản trong repo (`architecture.md`) là bản sao của `claude/architecture.md`.

## 1. Tổng quan

Học viên đăng nhập, chọn **khóa học** (SQL / Python / Excel For Data Analysis), rồi **chủ đề (topic)**, rồi đề trong topic đó (vd. *Joins & Unions* → `sql-001-revenue-by-category`), viết lời giải (SQL / Python `solve(...)` / công thức Excel trên bảng tính web), bấm **Run** (chạy trên data visible, xem output) hoặc **Submit** (chạy visible + hidden, nhận verdict, điểm và lý do đạt/không đạt của từng test). Việc chấm chạy bất đồng bộ qua queue, code học viên chỉ chạy trong Docker sandbox không network. Thương hiệu: **LYDATA** (logo `apps/web/public/brand/lydata-logo.svg`).

```mermaid
flowchart LR
  B[Browser<br/>Next.js 14 apps/web] -->|HTTPS, cookie JWT| A[FastAPI apps/api]
  A -->|SQL| P[(PostgreSQL)]
  A -->|enqueue job / rate limit| R[(Redis + arq)]
  A -->|read visible only| S1[(Bucket: practice-public<br/>visible data)]
  R --> W[Worker apps/worker<br/>arq]
  W -->|read/write results| P
  W -->|read tests input + expected| S2[(Bucket: practice-grading<br/>hidden + expected)]
  W -->|docker run, 1 container / test| X[Sandbox containers<br/>sandboxes/sql, python, excel]
  G[Git repo problems/] -->|scripts/sync_problems.py<br/>CI on main| S1
  G --> S2
  G --> P
```

Nguyên tắc cốt lõi:
- `problems/` (Git) là **source of truth** cho topic và đề. DB và bucket chỉ là bản build từ Git.
  Ngoại lệ (quyết định 2026-12-08, §12): khi `CONTENT_SOURCE=sanity`, **chữ** của topic (title, description), lesson và quiz lấy từ Sanity; Git vẫn là nguồn của đề, dataset, test, solution.
- SQL chạy trên **PostgreSQL 16** (đề, lời giải mẫu, sandbox và Run trên web cùng một dialect).
- Nội dung học viên nhìn thấy **song ngữ EN/VI** (quyết định 2026-11-17, thay quy tắc "chỉ tiếng Anh"): tiếng Anh là bản gốc, tiếng Việt là bản dịch đi kèm (UI, title, statement, editorial, insight, ghi chú lỗi, lý do của từng test). Tên bảng, tên cột, dữ liệu và code luôn tiếng Anh. Tài liệu nội bộ có thể tiếng Việt.
- **API không bao giờ chạm tới hidden data / expected / file `solution.*` dùng để chấm.** Chỉ worker đọc bucket `practice-grading`. Ngoại lệ có chủ đích: `editorial.md` / `editorial.vi.md` (lời giải + giải thích viết cho học viên, §3) được sync vào DB và trả qua `GET /problems/{slug}/editorial`.
- **Mọi test đều hiện cho học viên, dữ liệu test hidden thì không** (quyết định 2026-11-17): mỗi test có verdict + lý do không chứa dữ liệu (`grader/explain.py`, §4.3).
- **Sandbox chỉ nhận input của test**, không bao giờ nhận expected. So sánh output diễn ra ở worker, ngoài sandbox.
- Một package checker dùng chung: `packages/grader` (xem §2.1).

## 2. Cấu trúc repo

```
.
├── architecture.md
├── docker-compose.yml              # web, api, worker, postgres, grader-postgres, redis, minio (local S3)
├── docker-compose.override.yml     # SMTP_*, restart policy (docker-compose.yml trên máy dev đang read-only)
├── .dockerignore                   # sandbox images: packages/grader + sandboxes/excel/{package.json,run.mjs,functions.mjs}
├── pyproject.toml                  # uv workspace: packages/grader, apps/api, apps/worker
├── .github/workflows/ci.yml
├── packages/
│   └── grader/                     # shared checker package (pure Python, no web deps)
│       ├── pyproject.toml          # name = "grader"
│       ├── grader/
│       │   ├── spec.py             # pydantic models: TopicSpec (topic.yaml), ProblemSpec, CheckerConfig, TestSpec
│       │   ├── loader.py           # load_problem_dir(path), discover_topics(root), layout_errors(root), read_*_vi()
│       │   │                       # + excel: template.json hợp lệ, khớp target_cells, answer chỉ điền ô editable
│       │   ├── verdict.py          # Verdict enum, TestResult (+ explanation), aggregate()
│       │   ├── io.py               # load CSV by declared `tables` schema (load_table_pandas for Python); result.arrow
│       │   ├── compare.py          # compare_frames(actual, expected, cfg) -> (Verdict, reason)  (internal reason)
│       │   ├── explain.py          # explain(actual, expected, cfg) -> {code, params}: learner reason, no test data
│       │   ├── normalize.py        # NUMERIC (Decimal)->float, dates->ISO text, NULL handling, column names
│       │   ├── diagnose.py         # visible-only hints: Hint(code, message, params), bug_note / bug_note_vi
│       │   │                       # (sql | python | excel variants; excel wrong answers: JSON "bug" / "bug_vi")
│       │   ├── runners/            # executed INSIDE sandbox (and by scripts for trusted solutions)
│       │   │   ├── sql.py          # run_sql(code, tables, input_dir) -> DataFrame (PostgreSQL)
│       │   │   ├── python.py       # run_solve(code, tables, input_dir) -> DataFrame; solve_arguments(); SAFE_DUNDER_ATTRIBUTES
│       │   │   ├── function.py     # run_function(code, tables, input_dir, function) -> DataFrame (pyfunc: checker.function)
│       │   │   └── excel.py        # run_excel(code, tables, input_dir, template, target_cells) -> DataFrame
│       │   │                       # (gọi node run.mjs = Univer headless; §7)
│       │   ├── sql/
│       │   │   ├── preprocess.py   # preprocess(sql, source_dialect) -> postgres sql (hook for sqlglot)
│       │   │   ├── guard.py        # single statement, SELECT/WITH only (sqlglot AST, postgres dialect)
│       │   │   └── pg_server.py    # PostgreSQL to run on: GRADER_PG_DSN or a throwaway local cluster
│       │   ├── local.py            # grade_local(), compute_expected(), missing_required() — in-process grading
│       │   ├── excel/
│       │   │   ├── template.py     # ExcelTemplate (template.json), A1 refs, parse_formulas(), template_errors()
│       │   │   └── compare.py      # used_functions(), missing_functions(), required_functions_explanation()
│       │   └── cli.py              # `grader-run` entrypoint used by sandbox images (--type sql|python|excel)
│       └── tests/                  # pytest for checker (see §9); tests/fixtures/fake_excel_engine.mjs
├── apps/
│   ├── api/
│   │   ├── pyproject.toml
│   │   ├── alembic.ini
│   │   ├── alembic/versions/       # every DB change = 1 migration (0008 i18n + course, 0009 test reasons + score)
│   │   └── app/
│   │       ├── main.py             # FastAPI app, router include, CORS, exception handlers
│   │       ├── core/               # config.py (pydantic-settings), security.py (JWT, argon2), deps.py, ratelimit.py
│   │       ├── api/deps.py         # ... + get_lang / LangDep (?lang= or Accept-Language)
│   │       ├── db.py               # async SQLAlchemy engine/session
│   │       ├── models/             # SQLAlchemy ORM: user.py, problem.py, submission.py, progress.py
│   │       ├── schemas/            # Pydantic request/response: auth.py, problem.py, submission.py, admin.py
│   │       ├── routers/            # auth.py, problems.py, submissions.py, admin.py
│   │       ├── services/           # catalog (loc(en, vi)), submission_service.py, queue.py, storage_public.py
│   │       └── tests/
│   ├── worker/
│   │   ├── pyproject.toml          # depends on grader
│   │   ├── Dockerfile              # Python + Node + Univer (/opt/excel) để scripts chạy solution Excel
│   │   └── worker/
│   │       ├── main.py             # arq WorkerSettings + job grade_submission(ctx, id) + startup recovery
│   │       │                       # + start-up check that the 3 sandbox images exist (loud log if not)
│   │       ├── config.py           # WorkerSettings (.env): DB, Redis, grading bucket, sandbox limits
│   │       ├── grading.py          # claim -> tests -> sandbox per test -> grader.compare + explain -> aggregate -> save
│   │       │                       # excel: /job/excel.json (template + target_cells) + required_functions -> WA
│   │       ├── sandbox.py          # docker run wrapper: limits, mounts, OOM/timeout detection
│   │       ├── storage.py          # read practice-grading bucket, local cache by version
│   │       └── repo.py             # DB access for submissions/results/progress (SQL thuần)
│   └── web/
│       ├── package.json            # Next.js 14, TS strict, Tailwind, Monaco, react-resizable-panels, @univerjs/presets + preset-sheets-* 1.5.2
│       ├── next.config.mjs         # proxy /api/* -> FastAPI (cookie cùng domain, không CORS)
│       ├── public/brand/           # lydata-logo.svg (white on transparent; inverted on light surfaces), lydata-mark.svg
│       └── src/
│           ├── middleware.ts       # redirect unauthenticated -> /login (Next yêu cầu nằm trong src/)
│           ├── app/
│           │   ├── icon.svg                        # favicon (LYDATA mark)
│           │   ├── login/page.tsx
│           │   ├── forgot-password/page.tsx       # nhập email → luôn báo "check your inbox"
│           │   ├── reset-password/{page,layout}.tsx # đọc ?token=, xóa token khỏi URL, referrer: no-referrer
│           │   ├── courses/page.tsx                # danh sách khóa học
│           │   ├── courses/{sql,python,excel}-for-data-analysis/page.tsx # hub khóa học (components/courses/CourseHub)
│           │   ├── courses/data-foundations/page.tsx # hub khóa lý thuyết (components/courses/FoundationsHub)
│           │   ├── courses/statistics-for-data-analysis/page.tsx # hub khóa Xác suất thống kê (CourseHub, course `stats`)
│           │   ├── courses/{data-visualization,critical-thinking-problem-solving}/page.tsx # hub khóa lý thuyết `viz`, `ct` (FoundationsHub)
│           │   ├── problems/page.tsx               # list of topics (title, description, progress x/y solved)
│           │   ├── problems/[topic]/page.tsx       # problems of one topic + filter (difficulty, tag, status)
│           │   ├── problems/[topic]/[slug]/page.tsx # statement + editor + visible data + Run/Submit
│           │   ├── submissions/page.tsx            # my submissions
│           │   ├── submissions/[id]/page.tsx       # submission detail (per-test verdict + reason)
│           │   └── admin/{page.tsx, users/, problems/, submissions/}
│           ├── components/         # workspace/ (ProblemWorkspace: 2 cột, tab, output), editor/CodeEditor.tsx (Monaco,
│           │                       # sql + python), SubmissionResult.tsx (TestCard per test), DataTable.tsx, Badges.tsx,
│           │                       # Logo.tsx, courses/ (Sql/Python/Excel/Foundations/StatsIllustration, FoundationsHub), sheet/UniverSheet.tsx (Excel),
│           │                       # workspace/ExcelSolution.tsx (tab Solution dạng thang gợi ý cho Excel)
│           └── lib/
│               ├── api/client.ts   # fetch wrapper + poll submission; gửi Accept-Language theo ngôn ngữ đang chọn
│               ├── api/models.ts   # tạm viết tay theo apps/api/app/schemas; thay bằng api/types.ts
│               │                   # GENERATED from OpenAPI khi có job openapi-types (§9)
│               ├── sheet/          # a1.ts (A1 refs, shiftFormula), workbook.ts (template, answer, typed data),
│               │                   # functionHelp.ts (cú pháp + giải thích EN/VI của các hàm dùng trong khóa)
│               ├── i18n.tsx, i18n-extra.ts, i18n-diagnosis.ts, i18n-tests.ts, lang.ts
│               │                   # chuỗi UI EN/VI, render gợi ý chẩn đoán, render lý do của từng test
│               ├── courses.ts      # COURSES, courseHref, topicHref
│               ├── format.ts       # BRAND = "LYDATA", formatters
│               └── useUser.ts
├── sandboxes/
│   ├── sql/Dockerfile              # postgres:16 + python + grader, pre-initialized cluster, USER 10001
│   ├── python/Dockerfile           # python-slim + pandas/numpy + grader, USER 10001
│   └── excel/
│       ├── Dockerfile              # python-slim + grader + node (from node:22) + Univer, USER 10001
│       ├── package.json            # @univerjs/* 1.5.2 (ghim cùng phiên bản với apps/web)
│       ├── run.mjs                 # engine: sheets JSON (stdin) -> Univer headless -> target range values (stdout)
│       └── functions.mjs           # danh sách hàm Univer hỗ trợ (validate required_functions)
├── problems/                       # problem-as-code: problems/<topic>/<problem>/ (format §3)
└── scripts/
    ├── validate_problems.py        # CI gate, no network, no DB
    ├── sync_problems.py            # build + upload + upsert (manifest gồm cả trường *_vi, course)
    ├── sync_db.py
    ├── update_local.cmd            # máy dev (Docker): build image (cache), migrate, chỉ check Excel / validate đề / npm install khi có thay đổi (dev_state.py); `update_local.cmd full` ép chạy hết
    ├── update_content.cmd          # chỉ sync nội dung problems/ (không build, không migrate) — dùng khi chỉ sửa đề/lesson/quiz
    ├── dev_state.py                # so hash grader/sandboxes, package*.json, đề excel-* với lần chạy trước (build/dev_state.json)
    └── authoring/                  # gen_sql_datasets.py, ...; excel_authoring.py + gen_excel_<topic>.py (§3.1)
```

### 2.1. Checker dùng chung: `packages/grader`

Chọn **package riêng `packages/grader`** (không đặt trong `apps/worker/worker/checkers`). Lý do:
- 3 nơi cùng cần một logic chấm duy nhất: **worker** (so sánh), **sandbox image** (chạy code học viên), **scripts** (`validate_problems.py`, `sync_problems.py` chạy solution/wrong_solutions). Đặt trong worker sẽ kéo arq/redis/docker SDK vào sandbox và scripts.
- `grader.runners.sql` cần một PostgreSQL server: trong sandbox là cluster riêng của container; ở scripts/tests là `GRADER_PG_DSN` (service `grader-postgres` trong docker-compose) hoặc cluster tạm nếu máy có sẵn PostgreSQL (`grader/sql/pg_server.py`).
- `grader` thuần Python, không phụ thuộc FastAPI/arq/docker → test pytest nhanh, cài được vào sandbox image tối giản.
- Phân tầng rõ: `grader.runners.*` = **thực thi** (chạy trong sandbox, hoặc in-process khi code là solution tin cậy của tác giả); `grader.compare` / `grader.explain` / `grader.excel.compare` = **phán quyết** (chỉ chạy ở worker/scripts, nơi có expected).
- `apps/worker/worker/checkers/*` chỉ là lớp điều phối mỏng: tải data, gọi `sandbox.py`, gọi `grader.compare`, ghi DB. Không chứa logic so sánh.
- **Sandbox image chứa bản copy của `grader`** ⇒ mỗi lần đổi `packages/grader` phải build lại `practice-sandbox-sql`, `practice-sandbox-python` và `practice-sandbox-excel` (`scripts/update_local.cmd` làm việc này). Grader cũ trong sandbox là nguyên nhân System Error ngày 2026-11-17.

Excel (quyết định 2026-11-18): **cùng pipeline với SQL/Python**. `grader-run --type excel` (Python) kiểm answer, nạp data test theo `tables`, gọi engine Node `run.mjs` (Univer headless, quyết định 2026-11-18 phương án B) qua stdin/stdout, đọc vùng đáp án thành **một bảng** → `result.arrow`. Worker so sánh bằng `compare_frames` + `explain` như mọi loại đề, rồi kiểm `required_functions` (`grader.excel.compare`). Image worker/tools có Node + Univer (`/opt/excel`) để `sync`/`validate` chạy solution tin cậy in-process; công thức học viên chỉ chạy trong `practice-sandbox-excel`.

## 3. Format topic + đề (problem-as-code)

```
problems/
├── README.md
└── <topic-slug>/                     # vd. joins-and-unions, pandas-fundamentals, excel-essentials
    ├── topic.yaml                    # slug, course, title, title_vi, order, description, description_vi
    ├── lesson.md / lesson.vi.md, quizzes/<slug>.yaml
    └── <type>-<NNN>-<slug>/          # vd. sql-001-revenue-by-category, python-201-flight-load-factor, excel-101-...
        ├── problem.yaml              # có title + title_vi
        ├── statement.md              # tiếng Anh (bản gốc)
        ├── statement.vi.md           # bản dịch tiếng Việt (optional; thiếu thì hiện bản EN)
        ├── editorial.md / editorial.vi.md   # optional: các bước giải + reference + lỗi thường gặp (công khai)
        ├── insight.md / insight.vi.md       # optional: câu hỏi kinh doanh sau khi giải (Query → Insight)
        ├── starter.sql | starter.py | template.json (excel)
        ├── solution.sql | solution.py | solution_formulas.json
        ├── wrong_solutions/*.sql|*.py|*.json # expected verdict WA; `-- Bug:` / `# Bug:` + `Bug (vi):`; excel: "bug"/"bug_vi"
        └── data/{visible,sample_2,sample_3,hidden_1}/<table>.csv   # empty cell = NULL, dữ liệu tiếng Anh
```

Quy tắc layout (`grader.loader.layout_errors`, chạy trong `validate_problems.py` và `sync_problems.py`):
- Không có thư mục đề nằm trực tiếp dưới `problems/`; thư mục nào chứa đề phải có `topic.yaml` hợp lệ.
- `topic.yaml`: `slug` = tên thư mục (kebab-case), `course` (`sql`|`python`|`excel`|`foundations`|`stats`|`viz`|`ct`|`pyb`|`pyi`|`kpi`|`story`, mặc định `sql`), `title` / `title_vi`, `order` (số nguyên ≥ 0, **không trùng** giữa mọi topic của mọi khóa — SQL dùng 1–8, Python 101–108 (GroupBy 103 trước Data Cleaning 104), Excel 201–208, Data Foundations 301–308, Statistics 401–409, Data Visualization 501–507, Critical Thinking & Problem Solving 601–608, Python Beginner 701–708, Python Intermediate 801–808, KPI Metrics 901–908, Data Storytelling 1001–1007), `description` / `description_vi`. Đổi tên hiển thị = sửa `title`, giữ nguyên slug (URL, tiến độ).
- Khóa `foundations` (Data Foundations) là khóa **chỉ có lý thuyết**: topic có `lesson.md` (+ `lesson.vi.md`) và ≥ 1 quiz trong `quizzes/`, **không có đề** (loader báo lỗi nếu thiếu lesson/quiz hoặc có đề). Topic cuối `fnd-final-exam` chứa bài thi cuối khóa 20 câu. Mọi topic của khóa này miễn phí (`FREE_COURSES` trong `app/services/catalog.py`).
- Khóa `viz` (Data Visualization) và `ct` (Critical Thinking & Problem Solving) cũng **chỉ có lý thuyết** (`THEORY_ONLY_COURSES = {foundations, viz, ct}`): mỗi topic có lesson EN/VI + `-quiz-1` (khái niệm) + `-quiz-2` (tình huống luyện tập, chuyển từ bài sửa biểu đồ / sắp xếp / ghép cặp của mục lục). Quiz sinh bằng `scripts/authoring/gen_viz_quizzes.py`, `gen_ct_quizzes.py` (`theory_quiz_lib.py`). Topic đầu của mỗi khóa miễn phí (`free_topics`: `viz-principles`, `ct-critical-thinking`).
- Khóa `pyb` (Python Beginner, order 701–708, đề `python-7kn`) và `pyi` (Python Intermediate, order 801–808, đề `python-8kn`) dùng **chế độ pyfunc** (`FUNCTION_COURSES = {pyb, pyi}`): mọi đề có `checker.function` = `{entry, args: {table: kind}, catch, check_mutation, required_constructs, forbidden_constructs, harness}`. Mỗi đối số là một bảng CSV, đổi theo `kind` (records / list / scalar / mapping / keyed / rows / array / matrix). Kết quả trả về được đổi thành bảng (`grader/runners/function.py` `to_frame`), rồi so sánh như đề Python thường. `harness` là code tin cậy của tác giả chạy sau code học viên (class, generator, closure, kiểm tra không sửa input). Worker ghi `/job/function.json`. Code học viên chạy trong module thật ở `sys.modules`. Dunder được phép: `SAFE_DUNDER_ATTRIBUTES` (`__init__`, `__post_init__`, `__repr__`, `__str__`, `__eq__`, `__lt__`, `__len__`). Soạn bằng `scripts/authoring/pyfunc_authoring.py` + `gen_python_courses.py`.
- Khóa `kpi` (KPI Metrics, order 901–908, đề SQL `sql-8TN`) và `story` (Data Storytelling, order 1001–1007, đề SQL `sql-9TN`) là **khóa hỗn hợp** (`MIXED_COURSES = {kpi, story}`): topic có đề SQL hoặc chỉ có lesson + quiz. Đề SQL soạn bằng `scripts/authoring/sql_authoring.py` + `gen_kpi_story_courses.py` (biến `SQL_AUTHORING_PSQL` cho phép kiểm bằng psql CLI trên máy soạn).
- Quiz có thêm câu **kéo thả sắp xếp** (`kind: order`, `items` theo thứ tự đúng, `code: true` = Parsons có thụt lề). API xáo tất định, không gửi thụt lề; đáp án `{order, indents}`. Web: `components/lessons/OrderQuestion.tsx`.
- Migration `0015_python_kpi_story_courses` thêm `pyb`, `pyi`, `kpi`, `story`. Topic miễn phí: `pyb-basics`, `pyi-comprehensions`, `kpi-metric-kpi-okr`, `story-what-is-storytelling`.
- Khóa `stats` (Xác suất thống kê) chứa **đề Python** (`COURSE_PROBLEM_TYPES` trong `grader/loader.py`), số đề `python-9TN` (T = vị trí topic 1–9, N = đề trong topic), sinh bằng `scripts/authoring/gen_stats_course.py` + `stats_authoring.py`. Mỗi topic có lesson + 2 quiz; các bài nhập đáp số / kéo thả / ghép cặp của mục lục được chuyển thành câu trắc nghiệm trong quiz.
- `type` của đề phải thuộc các loại mà `course` của topic cho phép (mặc định: cùng tên với course). Số đề theo vị trí topic trong khóa: topic thứ k → `<type>-k01…k10` (Python `python-101…810`, Excel `excel-101…810`).
- Slug đề và số đề (`sql-001`, `python-201`) **duy nhất trên toàn repo**, không chỉ trong topic. Chuyển đề sang topic khác = di chuyển thư mục; `version` của đề không đổi (hash chỉ tính thư mục đề), topic được cập nhật ở lần sync sau.
- Thêm topic mới = tạo thư mục + `topic.yaml` + ít nhất 1 đề (topic rỗng bị báo lỗi).

`problem.yaml` (schema = `grader/spec.py`): `slug` (= tên thư mục), `title` (tiếng Anh), `title_vi`, `type` (sql|python|excel), `difficulty` (easy|medium|hard), `tags`, `dialect` (sql: `postgres`), `timeout_s`, `tables` (`{table: {column: POSTGRES_TYPE}}`; kiểu cho phép: SMALLINT, INTEGER, BIGINT, NUMERIC, NUMERIC(p,s), REAL, DOUBLE PRECISION, TEXT, BOOLEAN, DATE, TIMESTAMP — alias VARCHAR→TEXT, DECIMAL→NUMERIC, INT→INTEGER...), `checker` (`order_matters`, `check_column_names`, `float_tolerance`, `null_equals_zero`, `required_functions`, `target_cells`), `tests` (`id`, `hidden`, `weight`, optional `focus` = số thứ tự bullet `## Requirements` mà test này kiểm, `traps` = tên `wrong_solutions` test này phải bắt). Mỗi `tests[].id` phải có thư mục `data/<id>/`; test đầu là `visible` (công khai), test công khai đứng trước test ẩn; SQL/Python có ≥ 1 test ẩn, **Excel chỉ có 3 test công khai** (§3.1). `weight` vẫn được đọc nhưng **không còn dùng để tính điểm** (§4.3). Không còn field `lesson`: topic lấy từ thư mục cha.

Quy tắc checker (bất biến):
- Load CSV **theo khai báo `tables`** (tên cột, thứ tự, kiểu) — không auto-detect. Header CSV phải khớp đúng cột khai báo.
- Normalize: NUMERIC (PostgreSQL trả `Decimal`, vd. `SUM(bigint)`, `AVG`, `ROUND(x, 2)`) → float64, so sánh float với `float_tolerance`; int vs float so như số; DATE/TIMESTAMP → text ISO; NULL ≠ 0 trừ khi `null_equals_zero: true`.
- `order_matters: false` → so sánh **multiset** (đếm trùng lặp), không phải set.
- `check_column_names: true` → tên + số cột phải khớp; false → chỉ so theo vị trí.
- SQL: chỉ cho **một** statement, root là `SELECT`/`WITH` (kể cả `UNION`) — kiểm bằng `grader/sql/guard.py` (sqlglot, dialect `postgres`), và PostgreSQL tự chặn lần nữa (prepared statement, READ ONLY, role không quyền).

### 3.1. Đề Excel (đóng Open decision #4, 2026-11-18)

- **Sheet dữ liệu**: mỗi bảng trong `tables` → 1 sheet chỉ đọc cùng tên, header ở dòng 1, data từ dòng 2. DATE/TIMESTAMP → số serial Excel (1899-12-30 = 0), NUMERIC → số, BOOLEAN → TRUE/FALSE. Sheet dữ liệu giữ TEXT đúng là chữ (kể cả chữ trông giống số); chuỗi bắt đầu bằng `=` không được dùng làm dữ liệu.
- **`template.json`** (`grader/excel/template.py` `ExcelTemplate`): `{version: 1, answer_sheet: "Answer", cells: {"A1": "category", ...}, editable: ["B2:B9"], columns: {"B": {format: number|percent|date|text|boolean|general, decimals, width}}}`. `cells` = hằng số cố định (nhãn, input cho trước; không chứa công thức); `editable` = vùng học viên được gõ (không chồng lên `cells`); `columns` chỉ để hiển thị trên web.
- **`checker.target_cells`**: đúng **một** vùng trên sheet `Answer`, vd. `["A1:B11"]`. Dòng 1 của vùng = header cố định trong template (nhãn duy nhất, không editable) = tên cột của bảng đáp án; các dòng sau = giá trị; dòng trống cuối bị bỏ (mảng động spill số dòng thay đổi). Ô `""` = NULL, lỗi (`#N/A`, `#DIV/0!`…) = chuỗi.
- **Đáp án** (code học viên, `solution_formulas.json`, `wrong_solutions/*.json`): JSON `{"B2": "=SUMIFS(orders!D:D, orders!C:C, A2)", ...}`; chỉ ô editable (ô khác ⇒ CE), ≤ 2000 ô, ≤ 1000 ký tự/ô; giá trị không bắt đầu bằng `=` là hằng số. Wrong solution có thêm khóa `"bug"`, `"bug_vi"`.
- **3 test case công khai, không có test ẩn** (người dùng chọn 2026-11-18): cùng bố cục (cùng số dòng, vd. luôn 10 sản phẩm), khác giá trị ⇒ công thức theo dòng kéo xuống được, số gõ tay chỉ khớp một bộ dữ liệu. **Test case i kiểm đúng 1 yêu cầu**: statement có đúng 3 bullet `## Requirements`, `tests[i].focus = i`, `tests[i].traps = [wrong solution của yêu cầu đó]`, và dữ liệu test i được sinh để lộ lỗi đó (vd. tuần cuối là tuần cao nhất cho bẫy "bỏ sót dòng cuối"). `validate_problems.py` kiểm: solution không ra lỗi Excel, dùng đủ `required_functions`, các hàm đó có trong Univer (`functions.mjs`), đáp án 3 test khác nhau, và mỗi trap khai báo **trượt** đúng test của nó.
- **`required_functions`**: tên hàm viết hoa (`SUMIFS`, `XLOOKUP`). Giá trị đúng nhưng không gọi hàm bắt buộc ⇒ WA với lý do `required_functions {missing}` (chỉ tên hàm, an toàn cho test ẩn).
- **Soạn đề**: `scripts/authoring/gen_excel_<topic>.py` (dùng `excel_authoring.py`) sinh data theo seed cố định, file đề EN/VI, và tính đáp án thứ hai bằng pandas (làm tròn kiểu Excel). `--check` (trong container `tools`) so đáp án Univer với pandas trên mọi test **và** kiểm mỗi trap trượt đúng test của nó (`TRAP NOT CAUGHT`); `update_local.cmd` chạy bước này cho mọi `gen_excel_*.py` trước khi sync. Builder: `rowwise` (mỗi dòng dữ liệu một dòng đáp án), `summary` (1 dòng), `by_label` (nhãn cố định ở cột A, vd. vùng / tháng), `table` (bảng tự do, mảng tràn). Lưu ý: grader strip khoảng trắng hai đầu chuỗi ⇒ bẫy TRIM phải dựa vào khoảng trắng bên trong; không dùng `TODAY()` (dùng ô ngày báo cáo).
- **Editorial** (`## Approach` đánh số, ```` ```json ```` đáp án, `## Common mistakes` theo đúng thứ tự 3 yêu cầu) được tab Solution (`ExcelSolution.tsx`) dựng thành: các bước mở dần, bảng công thức theo kiểu điền ("gõ ở B2, kéo xuống tới B11"), nút **Nạp vào sheet**, thẻ hàm, và lỗi thường gặp kèm "Test case n bắt lỗi này".
- **Engine = Univer 1.5.2** (quyết định 2026-11-18, phương án B): có mọi hàm của 8 topic (`SUMIFS`…`AVERAGEIFS`, `MAXIFS`, `XLOOKUP`, `XMATCH`, `INDEX/MATCH`, `IFS`, `SWITCH`, `TEXTBEFORE/TEXTAFTER`, `TEXTJOIN`, `UNIQUE`, `SORT`, `SORTBY`, `FILTER`, `SEQUENCE`, `TAKE`, `LET`, `EOMONTH`, `EDATE`, `DATEDIF`, `NETWORKDAYS`, `RANK.EQ`, `LARGE`…) và tham chiếu vùng tràn `A2#`. Kiểm danh sách bằng `node sandboxes/excel/functions.mjs <HÀM...>`.
- **Bảng tính web** (`components/sheet/UniverSheet.tsx`, Univer preset sheets-core + filter + find-replace + conditional-formatting, load bằng `next/dynamic` `ssr: false`): ribbon, thanh công thức, gợi ý hàm, fill handle, copy/paste, undo/redo, định dạng số, freeze header, locale EN/VI và dark mode theo web. Sheet dữ liệu chỉ đọc; trên `Answer` chỉ ô `editable` (tô vàng) nhận giá trị; chặn thêm/xóa/di chuyển dòng-cột-tab (guard `BeforeCommandExecute` trên mutation, bỏ qua mutation kết quả công thức). **Không** bật Sort (sắp xếp dữ liệu làm bản xem trước khác bài chấm). Đáp án đọc lại sau mỗi `set-range-values` trên `Answer` (`getFormulas`/`getRawValues`) → JSON `{"B2": "=…"}`; Run/Submit gọi `endEditingAsync` trước. Ctrl+Enter = Run, Ctrl+Shift+Enter = Submit.

## 4. Data flow

### 4.1. Authoring → validate (CI) → sync

1. Tác giả tạo/sửa thư mục đề trong `problems/` (dataset sinh bằng script, seed cố định), mở PR.
2. CI chạy `scripts/validate_problems.py` (§9): schema yaml, cấu trúc file, CSV khớp `tables`, `solution` = AC mọi test, mỗi `wrong_solutions/*` = WA, guard SQL pass, kiểm riêng Excel (§3.1).
3. Merge vào `main` → job CI `sync` chạy `scripts/sync_problems.py` (có credential cả 2 bucket + DB):
   1. Validate lại.
   2. `version` = sha256 của toàn bộ file trong thư mục đề (sorted path + content), lấy 12 ký tự đầu.
   3. Nếu `(slug, version)` đã tồn tại → skip (idempotent).
   4. Chạy solution in-process bằng `grader.runners.*` trên từng test → `expected.arrow` (Excel: Univer qua `/opt/excel/run.mjs`).
   5. Upload (key bất biến theo version, không ghi đè):
      - `practice-public`: `problems/<slug>/<version>/visible/<table>.csv`, `.../visible/expected.csv`, `.../samples/<test_id>/` (test công khai)
      - `practice-grading`: `problems/<slug>/<version>/tests/<test_id>/input/<table>.csv`, `.../tests/<test_id>/expected.arrow`
   6. Trong 1 transaction: upsert `topics` (course, title/title_vi, order, description/description_vi), upsert `problems` (version mới, `topic_id`, statement EN/VI, editorial EN/VI, starter, checker_config...), thay `problem_tests` của đề. Input = `build/manifest.json` (`topics` + `problems[].topic`).
   7. Đề bị xóa khỏi repo → `is_published = false` (không xóa row, giữ lịch sử submission). Topic bị xóa khỏi repo → `is_published = false`.
- **Không sửa đề trực tiếp trong DB.** Ngoại lệ duy nhất: admin bật/tắt `is_published`.
- Version cũ giữ nguyên trên bucket để submission cũ vẫn tham chiếu được.

### 4.2. Run

1. Web `POST /api/submissions` `{problem_slug, code, mode: "run"}` (Excel: `code` = JSON đáp án).
2. API: auth, rate limit (Redis), kiểm đề published, tạo `submissions` (status `queued`, `problem_version` = version hiện tại), enqueue `grade_submission(submission_id)`, trả `202 {id}`.
3. Worker: load submission + `problem_tests` của version đó, **chỉ lấy test công khai**. Tải input từ `practice-grading` (cache local theo version).
4. Worker `docker run` sandbox, mount input read-only → sandbox trả `result.arrow` + `meta.json`.
5. Worker so với expected → verdict; lưu `submission_test_results` kèm **output (đã cắt, §6)**.
6. Web poll `GET /api/submissions/{id}` → nhận output của học viên (bảng), error message nếu CE/RE. Run không chấm (không AC/WA, không điểm, không lý do).
- Run **không** cập nhật `user_problem_progress`. Expected của test công khai được công khai; expected của test hidden thì tuyệt đối không.
- Excel: bảng tính web còn có **live preview** (Univer trong browser, trên data Test case 1 lấy từ `visible-data`, cùng engine với chấm) — chỉ để phản hồi tức thì, không ảnh hưởng chấm.

### 4.3. Submit

1. Như Run với `mode: "submit"`.
2. Worker chạy **mọi test** theo thứ tự trong yaml (công khai trước), mỗi test 1 container riêng. Không dừng sớm (điểm tính trên mọi test).
3. Mỗi test: verdict ∈ {AC, WA, RE, TLE, MLE, CE, SE}, runtime_ms, và (khi có output) **lý do cho học viên** `explanation = grader.explain(actual, expected, cfg)` → `{code, params}`:
   - `ok` · `column_count {expected, got, missing?, extra?}` · `column_names {missing, extra}` · `column_order` · `row_count {direction: fewer|more}` · `row_order` · `values {columns, hint: null_vs_zero|rounding|""}` · `row_mix` · `required_functions {missing}` (Excel).
   - Chỉ chứa tên cột/tên hàm (công khai trong đề) và chiều lệch; **không** chứa giá trị, số dòng, số thứ tự dòng ⇒ lưu và trả cho cả test hidden.
   - Với test hidden: **không lưu output, không lưu stderr/error message**; `reason` nội bộ của `compare_frames` chỉ ghi log worker. RE/TLE/MLE trên test hidden chỉ hiện loại lỗi.
4. Tổng hợp (`grader.verdict.aggregate`): có SE → SE (tự retry 1 lần, không tính attempt); CE → CE; tất cả AC → AC; còn lại → verdict của test lỗi đầu tiên theo thứ tự. **`score = floor(100 × số test AC / tổng số test)`**, mỗi test nặng như nhau.
5. Cập nhật `user_problem_progress` (attempts+1, best_score, solved_at nếu AC lần đầu).
6. Response poll: verdict tổng, score, danh sách `{test_id, hidden, verdict, runtime_ms, reason}`; chỉ test công khai có `output` và `error`. Chẩn đoán lưu cả bản EN và VI (`mistake_vi`, `pitfalls_vi`), API chọn theo ngôn ngữ.

## 5. DB schema (PostgreSQL)

| Bảng | Cột chính | Ghi chú |
|---|---|---|
| `users` | id (uuid pk), email (unique), password_hash, full_name, role (`student`\|`admin`), is_active, plan, premium_until, password_changed_at, created_at | Tạo bởi admin hoặc lần đầu đăng nhập Google/GitHub (`password_hash = '!oauth'`). JWT có `iat` < `password_changed_at` bị từ chối → đổi/đặt lại mật khẩu là đăng xuất mọi thiết bị khác |
| `password_reset_tokens` | id, user_id (fk, cascade), token_hash (unique, SHA-256), expires_at, used_at, created_at | Link "Forgot password": chỉ lưu hash, dùng 1 lần, hết hạn `PASSWORD_RESET_TTL_MIN` (30'), token mới hủy token cũ, tối đa `PASSWORD_RESET_PER_HOUR` (3) email/giờ/tài khoản |
| `topics` | id (pk), slug (unique), course (`sql`\|`python`\|`excel`\|`foundations`\|`stats`\|`viz`\|`ct`\|`pyb`\|`pyi`\|`kpi`\|`story`), title, title_vi, description, description_vi, ord (unique), is_published, synced_at | Chỉ `sync_problems.py` ghi (trừ is_published). Index `(course, ord)` |
| `problems` | id (pk), slug (unique), version, topic_id (fk → topics), type, title, title_vi, difficulty, tags (text[]), statement_md, statement_md_vi, editorial_md, editorial_md_vi, insight_question_vi, starter (text; excel: template.json), checker_config (jsonb), tables_schema (jsonb), visible_data_key, timeout_s, is_published, synced_at | Chỉ `sync_problems.py` ghi (trừ is_published). Thứ tự trong topic: theo slug (số đề). Cột `*_vi` rỗng ⇒ API trả bản EN |
| `problem_tests` | id, problem_id (fk), problem_version, test_id, hidden, weight, ord, data_key, expected_key | unique(problem_id, problem_version, test_id). **Không bao giờ map ra schema API** |
| `submissions` | id (uuid pk), user_id, problem_id, problem_version, mode (`run`\|`submit`), code, status (`queued`\|`running`\|`done`\|`failed`), verdict, score, runtime_ms, error (text, chỉ từ test công khai), diagnosis (jsonb), created_at, finished_at | index (user_id, problem_id, created_at desc). `score` = floor(100 × AC / số test) |
| `submission_test_results` | id, submission_id (fk), test_id, hidden, verdict, runtime_ms, output (jsonb, **NULL nếu hidden**), error, reason (jsonb `{code, params}` từ `grader.explain`, có cả cho hidden) | CHECK (NOT hidden OR (output IS NULL AND error IS NULL)) |
| `user_notes` | user_id, problem_id (pk kép), body, updated_at | Ghi chú riêng của học viên |
| `problem_mistakes` | problem_id, problem_version, name (pk), bug, bug_vi, output_key | Lời giải sai đã biết: ghi chú `Bug:` / `Bug (vi):` + key output của nó trên **test visible** (bucket grading). Chỉ worker đọc, không map ra API |
| `user_insights` | user_id, problem_id (pk kép), body, score, feedback (jsonb), graded_count, graded_at, updated_at | Insight viết bằng lời + phản hồi AI (theo ngôn ngữ học viên) |
| `user_problem_progress` | user_id, problem_id (pk kép), status (`attempted`\|`solved`), best_score, attempts, first_solved_at, last_submission_id, updated_at | Chỉ worker ghi, chỉ từ mode submit |
| `bookmarks` | user_id, problem_id (pk kép), created_at | API ghi (`PUT/DELETE /problems/{slug}/bookmark`) |

Migration đầu tiên: `apps/api/alembic/versions/0001_initial_schema.py` (DDL PostgreSQL thuần; `app/models.py` là bản mirror). Song ngữ + khóa học: `0008_i18n_courses.py`. Lý do từng test + điểm theo số test: `0009_test_reasons_equal_score.py`. Ràng buộc quan trọng nằm ngay trong DB: `CHECK (NOT hidden OR (output IS NULL AND error IS NULL))` trên `submission_test_results`, email luôn lowercase, enum dạng `CHECK ... IN (...)`. Driver: API dùng asyncpg (`DATABASE_URL=postgresql+asyncpg://...`, chạy được với event loop mặc định của Windows); Alembic và `scripts/sync_db.py` dùng psycopg (tự đổi driver trong URL). `problem_tests` giữ mọi version (sync chỉ thêm), để submission cũ vẫn tra được test của version nó đã chấm. Khóa Excel **không cần migration** (`topics.course` đã có `excel`, `problems.starter` chứa template). Khóa Data Foundations: `0012_foundations_course.py` (thêm `foundations` vào `ck_topics_course`). Khóa Xác suất thống kê: `0013_stats_course.py` (thêm `stats`). Khóa Data Visualization + Critical Thinking: `0014_viz_ct_courses.py` (thêm `viz`, `ct`). Python for Beginner / Intermediate, KPI Metrics, Data Storytelling: `0015_python_kpi_story_courses.py` (thêm `pyb`, `pyi`, `kpi`, `story`).
Mọi thay đổi → Alembic migration trong `apps/api/alembic/versions/`. Worker dùng SQL thuần trong `worker/repo.py` để không kéo FastAPI.

## 6. API contract (prefix `/api`, JSON, auth bằng JWT trong httpOnly cookie)

Ngôn ngữ nội dung: mọi endpoint trả nội dung đề/topic/chẩn đoán nhận `?lang=en|vi` hoặc header `Accept-Language` (bắt đầu bằng `vi` ⇒ tiếng Việt). Thiếu bản VI ⇒ trả EN.

| Method | Path | Quyền | Request → Response chính |
|---|---|---|---|
| POST | `/auth/login` | public | `{email, password}` → set cookie, `UserOut` |
| POST | `/auth/logout` | user | → 204 |
| GET | `/auth/me` | user | → `UserOut {id, email, full_name, role}` |
| GET | `/topics` | user | query `course` → `TopicListItem[] {slug, course, title, description, problem_count, solved_count}` theo `ord` (topic có ≥ 1 đề published, hoặc topic khóa `foundations` có lesson; `access` = `free` cho mọi topic `foundations`) |
| GET | `/topics/{slug}` | user | query `difficulty, tag, status` → `TopicDetail {slug, course, title, description, problems: ProblemListItem[]}` |
| GET | `/problems` | user | query `course, topic, type, difficulty, tag, q, status` → `ProblemListItem[] {slug, title, type, difficulty, topic_slug, tags, status (todo\|attempted\|solved), best_score, bookmarked}` |
| GET | `/problems/{slug}` | user | → `ProblemDetail {slug, version, title, type, difficulty, topic: {slug, title, course}, tags, statement_md, starter, tables_schema, timeout_s, checker_public, status, best_score, bookmarked, prev_slug, next_slug}` (prev/next trong cùng topic; Excel: `starter` = template.json) |
| PUT · DELETE | `/problems/{slug}/bookmark` | user | → `{bookmarked}` (idempotent) |
| GET | `/health` | public | → `{status: "ok"}` (kiểm tra kết nối DB) |
| GET | `/problems/{slug}/visible-data` | user | → `{tables: {name: {columns, rows (≤ 200)}}, expected: {columns, rows}, samples}` (đọc `practice-public`; chỉ test công khai) |
| GET | `/problems/{slug}/editorial` | user (cùng quyền truy cập như đề: Free/Premium) | → `EditorialOut {problem_slug, editorial_md}`; 404 `editorial_missing` nếu đề chưa có editorial |
| GET · PUT | `/notes` · `/notes/{slug}` | user | ghi chú riêng của học viên theo đề (`user_notes`); body rỗng = xóa |
| GET · POST | `/problems/{slug}/insight` | user | câu hỏi insight + insight của tôi; POST chỉ sau khi đã giải (403 `solve_first`), chấm bằng Claude nếu có `ANTHROPIC_API_KEY` (rubric: accuracy / relevance / action), rate limit theo ngày |
| PATCH | `/auth/me` · POST `/auth/password` | user | đổi tên hiển thị; đổi mật khẩu (tài khoản Google/GitHub không có mật khẩu); đổi xong cấp cookie mới cho thiết bị hiện tại, các thiết bị khác bị đăng xuất |
| POST | `/auth/forgot-password` | public | `{email}` → **luôn 204** (không lộ email có tồn tại hay không); email gửi sau response (BackgroundTasks) với link `{PUBLIC_BASE_URL}/reset-password?token=…` |
| POST | `/auth/reset-password/check` · `/auth/reset-password` | public | `{token}` → `{valid}`; `{token, new_password ≥ 8}` → 204, hoặc 400 `invalid_token` (sai / đã dùng / hết hạn / tài khoản bị khóa) |
| POST | `/submissions` | user | `{problem_slug, code, mode: run\|submit}` → `202 {id, status}`; 429 nếu vượt rate limit hoặc đang có job pending cùng đề |
| GET | `/submissions/{id}` | owner/admin | → `SubmissionOut {id, mode, status, verdict, score, problem_slug, problem_version, created_at, tests: TestResultOut[], diagnosis?}`; `DiagnosisHint {code, message, params}` |
| GET | `/submissions` | user | query `problem_slug, mode, limit, cursor` → submissions của chính mình (không kèm output) |
| GET | `/admin/users` · POST `/admin/users` · POST `/admin/users/import` · PATCH `/admin/users/{id}` | admin | CRUD/CSV import, reset password, is_active, role |
| GET | `/admin/problems` · PATCH `/admin/problems/{slug}` | admin | list kèm version/synced_at; PATCH chỉ `{is_published}` |
| GET | `/admin/submissions` | admin | filter user/problem/verdict; admin xem code, verdict từng test |
| POST | `/admin/submissions/{id}/rejudge` | admin | re-enqueue (dùng khi SE) |

- `TestResultOut = {test_id, hidden, verdict, runtime_ms, output?: {columns, rows, truncated}, error?: string, reason?: TestReason}` — `output`/`error` **chỉ có khi `hidden = false`**; `reason` có cho mọi test của Submit (Run: null).
- `TestReason = {code, params}` (§4.3). API chỉ cho qua các param trong whitelist `expected, got, missing, extra, direction, columns, hint`.
- `checker_public` = `{order_matters, check_column_names}` — whitelist field, không trả nguyên `checker_config`.
- Thêm `poll_after_ms` trong `SubmissionOut` khi status chưa `done`. (WebSocket/SSE để sau.)
- Lỗi chuẩn: `{detail: string, code: string}`.

## 7. Sandbox & giới hạn

`apps/worker/worker/sandbox.py` là nơi **duy nhất** gọi Docker. Mỗi test = 1 container mới, xóa ngay sau khi chạy.

| Giới hạn | Giá trị mặc định | Cách áp |
|---|---|---|
| Network | không | `--network none` |
| CPU | 1 core | `--cpus 1` |
| RAM | 512 MB, không swap (tính cả tmpfs) | `--memory 512m --memory-swap 512m` → OOMKilled ⇒ **MLE** |
| Thời gian | `timeout_s` của đề (wall) + overhead khởi động (python: 2s; excel: 5s vì Python + Node + Univer; sql: 5s vì phải khởi động PostgreSQL) | worker kill container ⇒ **TLE**. Trong sql, `statement_timeout = timeout_s` còn trả TLE sớm hơn |
| Process | 64 | `--pids-limit 64` |
| FS | read-only root, `/tmp` tmpfs (python, excel 64 MB; sql 192 MB vì chứa data dir PostgreSQL ~40 MB + dữ liệu test) | `--read-only --tmpfs /tmp:size=64m` (sql: `size=192m`) |
| User | non-root uid 10001 | `USER` trong Dockerfile + `--user 10001` + `--cap-drop ALL --security-opt no-new-privileges` |
| Mount | `/job` (code, tables.json, excel.json) ro; `/data` (input của **1 test**) ro; `/out` rw tmpfs 16 MB | không bao giờ mount expected |
| Output | ≤ 10.000 dòng / 16 MB | vượt ⇒ RE `output_too_large` |
| Runtime | khuyến nghị gVisor `--runtime runsc` trên host worker | host worker chuyên dụng, không chạy service khác |

Contract sandbox: entrypoint `grader-run --type sql|python|excel --job /job --data /data --out /out` ghi `/out/result.arrow` và `/out/meta.json {status: ok|ce|re|tle, error, runtime_ms}`. Exit code ≠ 0 hoặc thiếu `meta.json` ⇒ worker trả **SE**. Image sandbox phải được build lại mỗi khi `packages/grader` đổi (§2.1); worker log lỗi lúc khởi động nếu thiếu image.

Riêng từng loại:
- **SQL (PostgreSQL 16)**: image `sandboxes/sql` có sẵn một cluster đã `initdb` lúc build (`GRADER_PG_TEMPLATE`). Mỗi container: copy cluster vào `/tmp`, start PostgreSQL **chỉ Unix socket** (`listen_addresses=''`, fsync off), rồi `grader.runners.sql`:
  1. `guard` (theo dialect gốc) → `preprocess(sql, source_dialect)` → `guard` lại trên SQL PostgreSQL nếu có transpile. Lỗi ⇒ CE, chưa đụng DB.
  2. `CREATE DATABASE` scratch + `CREATE ROLE` learner (LOGIN, NOSUPERUSER, không quyền gì) tên ngẫu nhiên.
  3. Admin: `REVOKE ALL ... FROM PUBLIC`, tạo bảng theo `tables`, `COPY` CSV của test, `GRANT SELECT` các bảng đó cho learner; `ALTER ROLE learner SET temp_file_limit`.
  4. Kết nối bằng role learner với `default_transaction_read_only=on`, `statement_timeout=timeout_s`, chạy câu truy vấn **một lần dưới dạng prepared statement** (server từ chối nhiều statement), lấy tối đa 10.001 dòng.
  5. `DROP DATABASE ... WITH (FORCE)`, `DROP ROLE`; stop cluster khi process thoát.
  Map lỗi: syntax error (42601) ⇒ CE; `statement_timeout`/cancel (57014) ⇒ TLE; lỗi khác do câu truy vấn (cột không tồn tại, chia 0, cast sai, permission denied, ghi trong read-only) ⇒ RE; lỗi server/nạp dữ liệu ⇒ SE. Solution của tác giả luôn chạy như `postgres`.
  Ngoài sandbox (scripts, pytest, dev): cùng runner, server lấy từ `GRADER_PG_DSN` (service `grader-postgres`, chỉ dùng để chấm, không phải DB của app) hoặc cluster tạm nếu máy có PostgreSQL. Code tác giả là tin cậy nên chạy in-process được.
- **Python**: harness import code, gọi `solve(...)` với **tham số đặt theo tên bảng** (vd. `def solve(flights, routes)`; đề 1 bảng nhận một tham số tên bất kỳ; được khai báo tập con các bảng; tên lạ ⇒ RE). Bảng load bằng `grader.io.load_table_pandas` giống `pd.read_csv` (INTEGER → int64, hoặc float64 + NaN khi có ô trống; NUMERIC/REAL → float64; DATE/TIMESTAMP → datetime64; TEXT → object). `pd` và `np` có sẵn. Kết quả phải là `pd.DataFrame` (Series ⇒ RE kèm gợi ý); MultiIndex cột được gộp thành `a_b`; index bị bỏ qua. SyntaxError ⇒ CE.
- **Excel**: worker ghi `/job/excel.json = {template, target_cells}` (không bao giờ có expected). `grader.runners.excel`: parse đáp án (ô ngoài `editable` / JSON sai ⇒ CE) → nạp CSV theo `tables` (§3.1) → gửi sheets + sheet `Answer` cho `node /opt/excel/run.mjs` qua stdin → kiểm từng công thức (ngoặc/nháy cân bằng + lexer của Univer; không parse ⇒ CE `Cell B3: ...`) → Univer headless tính (`CalculationMode.FORCED`, chờ `onCalculationResultApplied`) → giá trị vùng `target_cells` (kể cả vùng tràn) → DataFrame → `result.arrow`. Hết `timeout_s` ⇒ TLE; Node lỗi/exit ≠ 0 ⇒ SE. Phiên bản `@univerjs/*` ghim giống nhau (1.5.2) ở `sandboxes/excel/package.json` và `apps/web/package.json`.

## 8. Quy tắc bảo mật hidden data (checklist)

- [ ] Bucket tách đôi: API chỉ có credential **read-only `practice-public`**; worker có read `practice-grading`; chỉ CI sync có write cả hai.
- [ ] Pydantic schema của API không có field nào chứa `data_key`, `expected_key`, `solution` (file chấm), hidden rows. Có test API kiểm OpenAPI không chứa các tên field cấm. Lời giải cho học viên chỉ đi qua field `editorial_md` (EN hoặc VI).
- [ ] `problems` không lưu file `solution.*` / `solution_formulas.json`; file này chỉ nằm trong Git + chạy lúc sync để tạo expected. `problems.editorial_md(_vi)` là nội dung viết riêng cho học viên (quyết định 2026-11-16). Editorial không bao giờ chứa data/expected của test hidden.
- [ ] Sandbox không bao giờ nhận expected; so sánh chỉ ở worker.
- [ ] Test hidden: không lưu/trả output, stderr, error message, row count, số thứ tự dòng, diff. Chỉ trả `verdict`, `runtime_ms` và `reason` của `grader.explain` (tên cột + chiều lệch) hoặc `required_functions` (tên hàm). Có pytest (`tests/test_explain.py::test_never_contains_data`, `tests/test_excel.py`) bảo đảm reason không chứa giá trị/số đếm; API lọc param theo whitelist.
- [ ] Chẩn đoán lỗi (`submissions.diagnosis`, `grader/diagnose.py`) chỉ dùng **test visible**: so output visible của học viên với output visible của `wrong_solutions` (tính lúc sync) và với expected visible. Khi chỉ test hidden sai: checklist chung + ghi chú lỗi thường gặp của tác giả, không có gì về data hidden. Run không có chẩn đoán (Run không chấm).
- [ ] Log worker có `reason` chi tiết nhưng không ghi nội dung data; log không gửi ra frontend.
- [ ] Không network trong sandbox ⇒ không exfiltrate trực tiếp; rate limit submit (mặc định 5/phút, 1 job pending/đề/user) để hạn chế dò dữ liệu qua verdict/timing/reason.
- [ ] `/admin/*` cũng không trả hidden data (admin xem đề trong Git).
- [ ] Frontend bundle không chứa data test nào ngoài visible lấy qua API (live preview Excel chỉ dùng `visible-data`).

## 9. Testing & CI (`.github/workflows/ci.yml`)

Job chạy trên mọi PR:
1. **lint**: `ruff`, `mypy` (packages/grader, apps/api, apps/worker); `eslint` + `tsc --noEmit` (apps/web).
2. **grader**: `pytest packages/grader/tests` — bắt buộc khi đổi bất kỳ file nào trong `packages/grader`, `apps/worker/worker/checkers`, `sandboxes/`. Gồm unit test compare/normalize (multiset, NULL, float tolerance, NUMERIC, tên cột), explain (mọi code + không lộ dữ liệu), verdict (điểm theo số test, làm tròn xuống), spec/loader (topic layout, course khớp type), runner Python (nhiều bảng, NaN, Series bị từ chối, MultiIndex), guard (chặn `INSERT/COPY/SET`, `pg_read_file`, `set_config`, `dblink`, multi-statement), runner SQL trên PostgreSQL thật (read-only, permission denied, timeout), **Excel** (`tests/test_excel.py`: template, A1, answer chỉ ô editable, required functions, contract runner với engine giả `fixtures/fake_excel_engine.mjs`; test engine Univer thật chạy khi `npm install` trong `sandboxes/excel`) và **regression trên `problems/`**: mọi `solution` = AC, mọi `wrong_solutions/*` = WA. Job CI cần service `postgres:16` + `GRADER_PG_DSN` (hoặc cài PostgreSQL trên runner) và Node 22 + `npm install --prefix sandboxes/excel`.
3. **validate_problems**: `python scripts/validate_problems.py problems/` (toàn bộ đề, chạy in-process, không DB/network).
4. **api**: pytest với Postgres service; `alembic upgrade head` trên DB trống + `alembic check` (autogenerate phải rỗng).
5. **openapi-types**: dump OpenAPI từ app → `openapi-typescript` → `git diff --exit-code apps/web/src/lib/api/types.ts`.
6. **sandbox-smoke**: build 3 image, chạy 1 đề mẫu mỗi loại qua `worker/sandbox.py` (kiểm TLE/MLE/network bị chặn).

Trên `main`: thêm job `sync` (§4.1) và build/push image (kể cả 3 sandbox image).

## 10. Quy ước code

- Mỗi code block trong tài liệu/PR ghi path file ở dòng đầu (`# apps/api/app/routers/problems.py`).
- Code comment, docstring, tên biến: **tiếng Anh**. Nội dung học viên thấy (UI, đề, thông báo lỗi, lý do test): **EN + VI** (bản EN là gốc). Dataset, tên bảng/cột: tiếng Anh.
- Thêm chuỗi UI ⇒ thêm cả khóa EN và VI trong `apps/web/src/lib/i18n*.ts`. Thêm đề ⇒ kèm `title_vi` và các file `*.vi.md`. Thêm code lý do trong `grader/explain.py` (hoặc `grader/excel/compare.py`) ⇒ thêm câu EN/VI trong `lib/i18n-tests.ts`.
- Python: 3.12, uv workspace, ruff + mypy strict cho `grader`. TS: strict, không `any` cho dữ liệu API.
- Thay đổi DB ⇒ model + Alembic migration trong cùng PR.
- Thay đổi API ⇒ Pydantic schema (`apps/api/app/schemas/`) + regenerate `apps/web/src/lib/api/types.ts` (`pnpm --filter web gen:api`) trong cùng PR.
- Thay đổi checker ⇒ kèm pytest trong `packages/grader/tests`, và build lại sandbox image.
- Verdict là enum chung `grader.verdict.Verdict` (`AC, WA, RE, TLE, MLE, CE, SE`); API và TS dùng cùng giá trị chuỗi.

Env vars chính:

| Biến | Dùng ở | Ý nghĩa |
|---|---|---|
| `DATABASE_URL` | api, worker, sync | Postgres |
| `REDIS_URL` | api, worker | arq queue + rate limit |
| `JWT_SECRET`, `JWT_TTL_MIN` | api | auth |
| `S3_ENDPOINT`, `S3_REGION` | api, worker, sync | R2/MinIO |
| `S3_PUBLIC_BUCKET`, `S3_PUBLIC_KEY_ID/SECRET` | api (ro), sync (rw) | visible data |
| `S3_GRADING_BUCKET`, `S3_GRADING_KEY_ID/SECRET` | worker (ro), sync (rw) | hidden + expected |
| `SANDBOX_IMAGE_SQL/PYTHON/EXCEL`, `SANDBOX_RUNTIME` | worker | image tag (`practice-sandbox-sql:latest`, `practice-sandbox-python:latest`, `practice-sandbox-excel:latest`), `runsc`/`runc` |
| `WORKER_CONCURRENCY`, `GRADER_CACHE_DIR` | worker | số job song song, cache data theo version |
| `GRADER_EXCEL_SCRIPT`, `GRADER_NODE` | sandbox excel, tools/worker image, dev | engine Excel (`/opt/excel/run.mjs`, mặc định `sandboxes/excel/run.mjs` ngoài Docker) và binary Node |
| `SQL_SOURCE_DIALECT` | worker/sandbox | `postgres` (mặc định) \| `bigquery` (transpile sang postgres) |
| `GRADER_PG_DSN` | scripts, pytest, dev | PostgreSQL dùng để chạy SQL ngoài sandbox (`grader-postgres`, port 5433). Trống ⇒ tự khởi động cluster tạm (Linux/macOS có PostgreSQL) |
| `GRADER_PG_TEMPLATE`, `GRADER_PG_BIN` | sandbox sql | cluster dựng sẵn để copy, thư mục binary PostgreSQL |
| `NEXT_PUBLIC_API_BASE_URL` | web | base URL API |
| `FREE_TOPICS` | api | topic miễn phí (mặc định `intro-to-sql`, `pandas-fundamentals`, `excel-essentials`, `stats-central-tendency`, `viz-principles`, `ct-critical-thinking`, `pyb-basics`, `pyi-comprehensions`, `kpi-metric-kpi-okr`, `story-what-is-storytelling`) |
| `SMTP_HOST/PORT/USERNAME/PASSWORD/SECURITY/FROM` | api | Gửi email quên mật khẩu (`app/services/mailer.py`, tiêu đề "Reset your LYDATA password"). `SMTP_HOST` trống ⇒ không gửi, link in ra log API (chỉ dùng ở máy dev). Khai báo trong `docker-compose.override.yml` |
| `PASSWORD_RESET_TTL_MIN`, `PASSWORD_RESET_PER_HOUR` | api | hạn của link (30'), số email/giờ/tài khoản (3) |

(Tên thương hiệu cố định trong code: `apps/web/src/lib/format.ts` `BRAND = "LYDATA"`; biến `NEXT_PUBLIC_BRAND_NAME` đã bỏ.)

## 11. Open decisions

1. ~~Dialect SQL~~ — **đã chốt: PostgreSQL 16** cho đề, lời giải mẫu, sandbox và Run trên web (Run trên browser, nếu làm, dùng PGlite — PostgreSQL WASM — để cùng dialect). DuckDB bị bỏ hoàn toàn. `preprocess` vẫn giữ nhánh `bigquery` → transpile sang postgres cho khóa học sau này.
2. ~~Hiển thị expected output của test visible khi Run~~ — **đã chốt: cho phép**. Quy tắc Project chỉ cấm data/expected của test **hidden**; statement.md đã chứa ví dụ output visible.
3. ~~Python nhiều bảng input~~ — **đã chốt (2026-11-17): tham số theo tên bảng** (`def solve(orders, sellers)`), xem §7.
4. ~~Format Excel~~ — **đã chốt (2026-11-18)**: §3.1 (template.json, sheet dữ liệu, đáp án JSON, `target_cells` = 1 bảng có header, bố cục cố định trên mọi test) + §7 Excel.
5. ~~Excel live preview~~ — **đã chốt (2026-11-18): có**, Univer trong browser trên data Test case 1 (cùng engine với chấm), chỉ để phản hồi; chấm vẫn ở server.
6. **Tối ưu container**: 1 container/test đơn giản, đúng TLE/MLE; nếu tải cao cân nhắc pool container hoặc 1 container/submission với limit per-test.
7. ~~Hiện test hidden cho học viên~~ — **đã chốt (2026-11-17)**: hiện tên + Đạt/Không đạt + lý do không chứa dữ liệu; giữ kín input/expected/output.
8. ~~Hàm HyperFormula chưa hỗ trợ~~ — **đã chốt (2026-11-18, phương án B): chuyển sang Univer 1.5.2** cho cả web và chấm (§3.1, §7). Còn phải đo trên máy dev: thời gian khởi động Univer trong sandbox (overhead 5 s) và RAM (512 MB).

## 12. Nội dung biên tập trên Sanity (quyết định 2026-12-08)

Mục tiêu: người vận hành sửa chữ mà không đụng code. Sanity project `1tukyhzu`, dataset `production` (**public**, gói Free).

**Nằm trên Sanity** (song ngữ EN/VI):
- `topicContent`: title, description, `lessonMd` (Markdown, giữ nguyên renderer hiện tại). ID `private.topic.<slug>`.
- `quiz`: câu trắc nghiệm (`options[].isCorrect`, đúng 1) và câu sắp xếp (`items` theo thứ tự đúng, `code`). ID `private.quiz.<slug>`.
- `course`: title, tagline, description, short, skills của 12 khóa (thay key `course.<key>.*`). ID `course-<key>`.
- `uiPage`: chữ giao diện của trang Khóa học, Bài nộp, Xếp hạng, Thảo luận, Bảng giá (+ FAQ). ID `ui-<page>`.

**Không** nằm trên Sanity: đề bài, dataset, test, solution, checker, số tiền gói (`payments.PLANS`), quyền Free/Premium, chữ chức năng (nút, lỗi, verdict, chẩn đoán).

Bảo mật: dataset public ⇒ lesson/quiz (nội dung Premium, đáp án) dùng ID có dấu chấm (`private.*`), Sanity chỉ trả cho request có token. Chỉ API đọc bằng `SANITY_READ_TOKEN` (Viewer). Web không giữ token, chỉ đọc `course` + `uiPage`. Không upload ảnh bài học lên Sanity (asset luôn public); ảnh vẫn ở `apps/web/public/lessons/`.

Luồng:
- Lesson/quiz/topic: Publish → webhook (ký bằng `SANITY_WEBHOOK_SECRET`) → API `POST /api/internal/sanity/webhook` → đọc Sanity → validate (như `grader.lessons`) → ghi `topics` (title, description, lesson_md*) và `quizzes` trong 1 transaction. Không hợp lệ ⇒ không ghi, log lỗi. Lệnh đồng bộ toàn bộ: `scripts/sync_sanity.cmd`; deploy cũng chạy đồng bộ toàn bộ.
- `sync_problems.py` khi `CONTENT_SOURCE=sanity`: không ghi title/description topic, lesson, quiz.
- Chữ UI: web (server) đọc Sanity, tag `sanity`, revalidate 3600s; webhook → `POST /revalidate/sanity` (ngoài `/api` vì `/api/*` proxy sang FastAPI) → `revalidateTag`. Chữ trống hoặc sai biến `{x}` ⇒ dùng chữ mặc định trong `lib/i18n*.ts`. Công tắc `UI_TEXT_SOURCE=sanity|off`.
- Không đổi schema DB.

Studio: `apps/studio` (app riêng, deploy lên hosting của Sanity; không nhúng vào `apps/web` để giữ Next 14 / React 18). Migrate: `scripts/sanity/migrate.mjs` (idempotent, `--dry-run`), kiểm hai chiều Sanity → YAML/MD khớp Git trước khi bật `CONTENT_SOURCE=sanity`.

Rollback: History của document trong Studio; `CONTENT_SOURCE=git` + `update_content.cmd`; `UI_TEXT_SOURCE=off`; `git revert`.
