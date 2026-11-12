# Architecture — Web luyện tập SQL/Excel/Python có chấm tự động

> Tài liệu kiến trúc bắt buộc. Mọi code (web, api, worker, sandbox, scripts) phải bám theo đúng path, tên module và contract ở đây. Muốn lệch khỏi tài liệu → sửa tài liệu này trước (PR riêng), rồi mới code.
> Quyết định gốc: xem `claude/decisions.md` trong Project.

## 1. Tổng quan

Học viên đăng nhập, chọn **chủ đề (topic)** rồi chọn đề trong topic đó (vd. Problems → *Joins & Unions* → `sql-001-revenue-by-category`), viết lời giải (SQL / Python `solve(df)` / công thức Excel trên bảng tính web), bấm **Run** (chạy trên data visible, xem output) hoặc **Submit** (chạy visible + hidden, nhận verdict). Việc chấm chạy bất đồng bộ qua queue, code học viên chỉ chạy trong Docker sandbox không network.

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
- SQL chạy trên **PostgreSQL 16** (đề, lời giải mẫu, sandbox và Run trên web cùng một dialect).
- Nội dung học viên nhìn thấy (title, statement, dataset, thông báo lỗi của checker, UI) bằng **tiếng Anh**. Tài liệu nội bộ, comment review có thể tiếng Việt.
- **API không bao giờ chạm tới hidden data / expected / solution.** Chỉ worker đọc bucket `practice-grading`.
- **Sandbox chỉ nhận input của test**, không bao giờ nhận expected. So sánh output diễn ra ở worker, ngoài sandbox.
- Một package checker dùng chung: `packages/grader` (xem §2.1).

## 2. Cấu trúc repo

```
.
├── architecture.md
├── docker-compose.yml              # web, api, worker, postgres, grader-postgres, redis, minio (local S3)
├── pyproject.toml                  # uv workspace: packages/grader, apps/api, apps/worker
├── .github/workflows/ci.yml
├── packages/
│   └── grader/                     # shared checker package (pure Python, no web deps)
│       ├── pyproject.toml          # name = "grader"
│       ├── grader/
│       │   ├── spec.py             # pydantic models: TopicSpec (topic.yaml), ProblemSpec, CheckerConfig, TestSpec
│       │   ├── loader.py           # load_problem_dir(path), discover_topics(root), layout_errors(root)
│       │   ├── verdict.py          # Verdict enum, TestResult, aggregate()
│       │   ├── io.py               # load CSV by declared `tables` schema; read/write result.arrow
│       │   ├── compare.py          # compare_frames(actual, expected, cfg) -> (Verdict, reason)
│       │   ├── normalize.py        # NUMERIC (Decimal)->float, dates->ISO text, NULL handling, column names
│       │   ├── runners/            # executed INSIDE sandbox (and by scripts for trusted solutions)
│       │   │   ├── sql.py          # run_sql(code, tables, input_dir) -> DataFrame (PostgreSQL)
│       │   │   └── python.py       # run_solve(code, tables, input_dir) -> DataFrame
│       │   ├── sql/
│       │   │   ├── preprocess.py   # preprocess(sql, source_dialect) -> postgres sql (hook for sqlglot)
│       │   │   ├── guard.py        # single statement, SELECT/WITH only (sqlglot AST, postgres dialect)
│       │   │   └── pg_server.py    # PostgreSQL to run on: GRADER_PG_DSN or a throwaway local cluster
│       │   ├── local.py            # grade_local(), compute_expected() — in-process grading for scripts/tests
│       │   ├── excel/
│       │   │   └── compare.py      # compare target_cells values (Python side)
│       │   └── cli.py              # `grader-run` entrypoint used by sandbox images
│       └── tests/                  # pytest for checker (see §8)
├── apps/
│   ├── api/
│   │   ├── pyproject.toml
│   │   ├── alembic.ini
│   │   ├── alembic/versions/       # every DB change = 1 migration
│   │   └── app/
│   │       ├── main.py             # FastAPI app, router include, CORS, exception handlers
│   │       ├── core/               # config.py (pydantic-settings), security.py (JWT, argon2), deps.py, ratelimit.py
│   │       ├── db.py               # async SQLAlchemy engine/session
│   │       ├── models/             # SQLAlchemy ORM: user.py, problem.py, submission.py, progress.py
│   │       ├── schemas/            # Pydantic request/response: auth.py, problem.py, submission.py, admin.py
│   │       ├── routers/            # auth.py, problems.py, submissions.py, admin.py
│   │       ├── services/           # problem_service.py, submission_service.py, queue.py (arq enqueue), storage_public.py
│   │       └── tests/
│   ├── worker/
│   │   ├── pyproject.toml          # depends on grader
│   │   ├── Dockerfile
│   │   └── worker/
│   │       ├── main.py             # arq WorkerSettings + job grade_submission(ctx, id) + startup recovery
│   │       ├── config.py           # WorkerSettings (.env): DB, Redis, grading bucket, sandbox limits
│   │       ├── grading.py          # claim -> tests -> sandbox per test -> grader.compare -> aggregate -> save
│   │       ├── sandbox.py          # docker run wrapper: limits, mounts, OOM/timeout detection
│   │       ├── storage.py          # read practice-grading bucket, local cache by version
│   │       └── repo.py             # DB access for submissions/results/progress (SQL thuần)
│   │       # sql + python dùng chung grading.py (sandbox trả result.arrow). Excel sẽ thêm nhánh
│   │       # judge riêng (grader.excel.compare) khi chốt Open decision #4.
│   └── web/
│       ├── package.json            # Next.js 14, TS strict, Tailwind, Monaco, react-resizable-panels
│       ├── next.config.mjs         # proxy /api/* -> FastAPI (cookie cùng domain, không CORS)
│       └── src/
│           ├── middleware.ts       # redirect unauthenticated -> /login (Next yêu cầu nằm trong src/)
│           ├── app/
│           │   ├── login/page.tsx
│           │   ├── problems/page.tsx               # list of topics (title, description, progress x/y solved)
│           │   ├── problems/[topic]/page.tsx       # problems of one topic + filter (difficulty, tag, status)
│           │   ├── problems/[topic]/[slug]/page.tsx # statement + editor + visible data + Run/Submit
│           │   ├── submissions/page.tsx            # my submissions
│           │   ├── submissions/[id]/page.tsx       # submission detail (per-test verdict)
│           │   └── admin/{page.tsx, users/, problems/, submissions/}
│           ├── components/         # workspace/ (ProblemWorkspace: 2 cột, tab, output), editor/CodeEditor.tsx (Monaco,
│           │                       # sql + python), SubmissionResult.tsx, DataTable.tsx, Badges.tsx;
│           │                       # sheet/SpreadsheetEditor.tsx (HyperFormula) khi làm Excel
│           └── lib/
│               ├── api/client.ts   # fetch wrapper + poll submission
│               ├── api/models.ts   # tạm viết tay theo apps/api/app/schemas; thay bằng api/types.ts
│               │                   # GENERATED from OpenAPI khi có job openapi-types (§9)
│               └── useUser.ts
├── sandboxes/
│   ├── sql/Dockerfile              # postgres:16 + python + grader, pre-initialized cluster, USER 10001
│   ├── python/Dockerfile           # python-slim + pandas/numpy + grader, USER 10001
│   └── excel/
│       ├── Dockerfile              # node-slim + hyperformula, USER 10001
│       └── run.mjs                 # load template + data + formulas -> evaluate -> result.json
├── problems/                       # problem-as-code: problems/<topic>/<problem>/ (format §3)
└── scripts/
    ├── validate_problems.py        # CI gate, no network, no DB
    ├── sync_problems.py            # build + upload + upsert
    └── authoring/gen_sql_datasets.py
```

### 2.1. Checker dùng chung: `packages/grader`

Chọn **package riêng `packages/grader`** (không đặt trong `apps/worker/worker/checkers`). Lý do:
- 3 nơi cùng cần một logic chấm duy nhất: **worker** (so sánh), **sandbox image** (chạy code học viên), **scripts** (`validate_problems.py`, `sync_problems.py` chạy solution/wrong_solutions). Đặt trong worker sẽ kéo arq/redis/docker SDK vào sandbox và scripts.
- `grader.runners.sql` cần một PostgreSQL server: trong sandbox là cluster riêng của container; ở scripts/tests là `GRADER_PG_DSN` (service `grader-postgres` trong docker-compose) hoặc cluster tạm nếu máy có sẵn PostgreSQL (`grader/sql/pg_server.py`).
- `grader` thuần Python, không phụ thuộc FastAPI/arq/docker → test pytest nhanh, cài được vào sandbox image tối giản.
- Phân tầng rõ: `grader.runners.*` = **thực thi** (chạy trong sandbox, hoặc in-process khi code là solution tin cậy của tác giả); `grader.compare` / `grader.excel.compare` = **phán quyết** (chỉ chạy ở worker/scripts, nơi có expected).
- `apps/worker/worker/checkers/*` chỉ là lớp điều phối mỏng: tải data, gọi `sandbox.py`, gọi `grader.compare`, ghi DB. Không chứa logic so sánh.

Excel là ngoại lệ về runtime: thực thi bằng Node (`sandboxes/excel/run.mjs`), nhưng phán quyết vẫn ở `grader.excel.compare` (Python).

## 3. Format topic + đề (problem-as-code)

```
problems/
├── README.md
└── <topic-slug>/                     # vd. joins-and-unions, subqueries-and-ctes, cohort-and-rfm-analysis
    ├── topic.yaml                    # slug (= tên thư mục), title, order, description
    └── <type>-<NNN>-<slug>/          # vd. sql-001-revenue-by-category
        ├── problem.yaml
        ├── statement.md              # tiếng Anh
        ├── starter.sql | starter.py | template.json (excel)
        ├── solution.sql | solution.py | solution_formulas.json
        ├── wrong_solutions/*.sql     # expected verdict WA (regression test)
        └── data/{visible,hidden_1,hidden_2,...}/<table>.csv   # empty cell = NULL, dữ liệu tiếng Anh
```

Quy tắc layout (`grader.loader.layout_errors`, chạy trong `validate_problems.py` và `sync_problems.py`):
- Không có thư mục đề nằm trực tiếp dưới `problems/`; thư mục nào chứa đề phải có `topic.yaml` hợp lệ.
- `topic.yaml`: `slug` = tên thư mục (kebab-case), `title` (hiển thị, vd. "Introduction to SQL"), `order` (số nguyên ≥ 0, **không trùng** giữa các topic — quyết định thứ tự hiển thị), `description`.
- Slug đề và số đề (`sql-001`) **duy nhất trên toàn repo**, không chỉ trong topic. Chuyển đề sang topic khác = di chuyển thư mục; `version` của đề không đổi (hash chỉ tính thư mục đề), topic được cập nhật ở lần sync sau.
- Thêm topic mới = tạo thư mục + `topic.yaml` + ít nhất 1 đề (topic rỗng bị báo lỗi).

`problem.yaml` (schema = `grader/spec.py`): `slug` (= tên thư mục), `title` (tiếng Anh), `type` (sql|python|excel), `difficulty` (easy|medium|hard), `tags`, `dialect` (sql: `postgres`), `timeout_s`, `tables` (`{table: {column: POSTGRES_TYPE}}`; kiểu cho phép: SMALLINT, INTEGER, BIGINT, NUMERIC, NUMERIC(p,s), REAL, DOUBLE PRECISION, TEXT, BOOLEAN, DATE, TIMESTAMP — alias VARCHAR→TEXT, DECIMAL→NUMERIC, INT→INTEGER...), `checker` (`order_matters`, `check_column_names`, `float_tolerance`, `null_equals_zero`, `required_functions`, `target_cells`), `tests` (`id`, `hidden`, `weight`). Mỗi `tests[].id` phải có thư mục `data/<id>/`; đúng 1 test `hidden: false` tên `visible`. Không còn field `lesson`: topic lấy từ thư mục cha.

Quy tắc checker (bất biến):
- Load CSV **theo khai báo `tables`** (tên cột, thứ tự, kiểu) — không auto-detect. Header CSV phải khớp đúng cột khai báo.
- Normalize: NUMERIC (PostgreSQL trả `Decimal`, vd. `SUM(bigint)`, `AVG`, `ROUND(x, 2)`) → float64, so sánh float với `float_tolerance`; int vs float so như số; DATE/TIMESTAMP → text ISO; NULL ≠ 0 trừ khi `null_equals_zero: true`.
- `order_matters: false` → so sánh **multiset** (đếm trùng lặp), không phải set.
- `check_column_names: true` → tên + số cột phải khớp; false → chỉ so theo vị trí.
- SQL: chỉ cho **một** statement, root là `SELECT`/`WITH` (kể cả `UNION`) — kiểm bằng `grader/sql/guard.py` (sqlglot, dialect `postgres`), và PostgreSQL tự chặn lần nữa (prepared statement, READ ONLY, role không quyền).

## 4. Data flow

### 4.1. Authoring → validate (CI) → sync

1. Tác giả tạo/sửa thư mục đề trong `problems/` (dataset sinh bằng `scripts/authoring/gen_sql_datasets.py`, seed cố định), mở PR.
2. CI chạy `scripts/validate_problems.py` (§8): schema yaml, cấu trúc file, CSV khớp `tables`, `solution` = AC mọi test, mỗi `wrong_solutions/*` = WA, guard SQL pass.
3. Merge vào `main` → job CI `sync` chạy `scripts/sync_problems.py` (có credential cả 2 bucket + DB):
   1. Validate lại.
   2. `version` = sha256 của toàn bộ file trong thư mục đề (sorted path + content), lấy 12 ký tự đầu.
   3. Nếu `(slug, version)` đã tồn tại → skip (idempotent).
   4. Chạy solution in-process bằng `grader.runners.*` trên từng test → `expected.arrow`.
   5. Upload (key bất biến theo version, không ghi đè):
      - `practice-public`: `problems/<slug>/<version>/visible/<table>.csv`, `.../visible/expected.csv` (expected của test visible — được phép công khai)
      - `practice-grading`: `problems/<slug>/<version>/tests/<test_id>/input/<table>.csv`, `.../tests/<test_id>/expected.arrow`
   6. Trong 1 transaction: upsert `topics` (title, order, description), upsert `problems` (version mới, `topic_id`, statement, starter, checker_config...), thay `problem_tests` của đề. Input = `build/manifest.json` (`topics` + `problems[].topic`).
   7. Đề bị xóa khỏi repo → `is_published = false` (không xóa row, giữ lịch sử submission). Topic bị xóa khỏi repo → `is_published = false`.
- **Không sửa đề trực tiếp trong DB.** Ngoại lệ duy nhất: admin bật/tắt `is_published`.
- Version cũ giữ nguyên trên bucket để submission cũ vẫn tham chiếu được.

### 4.2. Run

1. Web `POST /api/submissions` `{problem_slug, code, mode: "run"}`.
2. API: auth, rate limit (Redis), kiểm đề published, tạo `submissions` (status `queued`, `problem_version` = version hiện tại), enqueue `grade_submission(submission_id)`, trả `202 {id}`.
3. Worker: load submission + `problem_tests` của version đó, **chỉ lấy test `visible`**. Tải input từ `practice-grading` (cache local theo version).
4. Worker `docker run` sandbox, mount input read-only → sandbox trả `result.arrow` + `meta.json`.
5. Worker so với expected visible → verdict; lưu `submission_test_results` kèm **output (đã cắt, §6)**.
6. Web poll `GET /api/submissions/{id}` → nhận output của học viên (bảng), verdict test visible, error message nếu CE/RE. Web hiển thị cạnh expected visible (lấy từ `GET /problems/{slug}/visible-data`) để học viên đối chiếu.
- Run **không** cập nhật `user_problem_progress`. Expected của test visible được công khai (statement.md vốn đã có ví dụ output); expected của test hidden thì tuyệt đối không.

### 4.3. Submit

1. Như Run với `mode: "submit"`.
2. Worker chạy **mọi test** theo thứ tự trong yaml (visible trước), mỗi test 1 container riêng. Không dừng sớm (để tính score theo weight).
3. Mỗi test: verdict ∈ {AC, WA, RE, TLE, MLE, CE, SE}, runtime_ms. Với test hidden: **không lưu output, không lưu stderr/error message**; `reason` nội bộ chỉ ghi log worker.
4. Tổng hợp (`grader.verdict.aggregate`): có SE → SE (tự retry 1 lần, không tính attempt); CE → CE; tất cả AC → AC; còn lại → verdict của test lỗi đầu tiên theo thứ tự. `score = 100 * Σweight(AC) / Σweight`.
5. Cập nhật `user_problem_progress` (attempts+1, best_score, solved_at nếu AC lần đầu).
6. Response poll: verdict tổng, score, danh sách `{test_id, hidden, verdict, runtime_ms}`; chỉ test visible có `output` và `error`.

## 5. DB schema (PostgreSQL)

| Bảng | Cột chính | Ghi chú |
|---|---|---|
| `users` | id (uuid pk), email (unique), password_hash, full_name, role (`student`\|`admin`), is_active, created_at | Không tự đăng ký; admin tạo/import |
| `topics` | id (pk), slug (unique), title, description, ord (unique), is_published, synced_at | Chỉ `sync_problems.py` ghi (trừ is_published) |
| `problems` | id (pk), slug (unique), version, topic_id (fk → topics), type, title, difficulty, tags (text[]), statement_md, starter (text; excel: template json), checker_config (jsonb), tables_schema (jsonb), visible_data_key, timeout_s, is_published, synced_at | Chỉ `sync_problems.py` ghi (trừ is_published). Thứ tự trong topic: theo slug (số đề) |
| `problem_tests` | id, problem_id (fk), problem_version, test_id, hidden, weight, ord, data_key, expected_key | unique(problem_id, problem_version, test_id). **Không bao giờ map ra schema API** |
| `submissions` | id (uuid pk), user_id, problem_id, problem_version, mode (`run`\|`submit`), code, status (`queued`\|`running`\|`done`\|`failed`), verdict, score, runtime_ms, error (text, chỉ từ test visible), created_at, finished_at | index (user_id, problem_id, created_at desc) |
| `submission_test_results` | id, submission_id (fk), test_id, hidden, verdict, runtime_ms, output (jsonb, **NULL nếu hidden**) | CHECK (NOT hidden OR output IS NULL) |
| `user_problem_progress` | user_id, problem_id (pk kép), status (`attempted`\|`solved`), best_score, attempts, first_solved_at, last_submission_id, updated_at | Chỉ worker ghi, chỉ từ mode submit |
| `bookmarks` | user_id, problem_id (pk kép), created_at | API ghi (`PUT/DELETE /problems/{slug}/bookmark`) |

Migration đầu tiên: `apps/api/alembic/versions/0001_initial_schema.py` (DDL PostgreSQL thuần; `app/models.py` là bản mirror). Ràng buộc quan trọng nằm ngay trong DB: `CHECK (NOT hidden OR (output IS NULL AND error IS NULL))` trên `submission_test_results`, email luôn lowercase, enum dạng `CHECK ... IN (...)`. Driver: API dùng asyncpg (`DATABASE_URL=postgresql+asyncpg://...`, chạy được với event loop mặc định của Windows); Alembic và `scripts/sync_db.py` dùng psycopg (tự đổi driver trong URL). `problem_tests` giữ mọi version (sync chỉ thêm), để submission cũ vẫn tra được test của version nó đã chấm.
Mọi thay đổi → Alembic migration trong `apps/api/alembic/versions/`. Worker dùng chung models qua module `apps/api/app/models` (cài `apps/api` như dependency) hoặc SQL thuần trong `worker/repo.py` — chọn SQL thuần để worker không kéo FastAPI.

## 6. API contract (prefix `/api`, JSON, auth bằng JWT trong httpOnly cookie)

| Method | Path | Quyền | Request → Response chính |
|---|---|---|---|
| POST | `/auth/login` | public | `{email, password}` → set cookie, `UserOut` |
| POST | `/auth/logout` | user | → 204 |
| GET | `/auth/me` | user | → `UserOut {id, email, full_name, role}` |
| GET | `/topics` | user | → `TopicListItem[] {slug, title, description, problem_count, solved_count}` theo `ord` (chỉ topic có ≥ 1 đề published) |
| GET | `/topics/{slug}` | user | query `difficulty, tag, status` → `TopicDetail {slug, title, description, problems: ProblemListItem[]}` |
| GET | `/problems` | user | query `topic, type, difficulty, tag, q, status` → `ProblemListItem[] {slug, title, type, difficulty, topic_slug, tags, status (todo\|attempted\|solved), best_score, bookmarked}` |
| GET | `/problems/{slug}` | user | → `ProblemDetail {slug, version, title, type, difficulty, topic: {slug, title}, tags, statement_md, starter, tables_schema, timeout_s, checker_public, status, best_score, bookmarked, prev_slug, next_slug}` (prev/next trong cùng topic) |
| PUT · DELETE | `/problems/{slug}/bookmark` | user | → `{bookmarked}` (idempotent) |
| GET | `/health` | public | → `{status: "ok"}` (kiểm tra kết nối DB) |
| GET | `/problems/{slug}/visible-data` | user | → `{tables: {name: {columns, rows (≤ 200)}}, expected: {columns, rows}}` (đọc `practice-public`; chỉ test visible) |
| POST | `/submissions` | user | `{problem_slug, code, mode: run\|submit}` → `202 {id, status}`; 429 nếu vượt rate limit hoặc đang có job pending cùng đề |
| GET | `/submissions/{id}` | owner/admin | → `SubmissionOut {id, mode, status, verdict, score, problem_slug, problem_version, created_at, tests: TestResultOut[]}` |
| GET | `/submissions` | user | query `problem_slug, mode, limit, cursor` → submissions của chính mình (không kèm output) |
| GET | `/admin/users` · POST `/admin/users` · POST `/admin/users/import` · PATCH `/admin/users/{id}` | admin | CRUD/CSV import, reset password, is_active, role |
| GET | `/admin/problems` · PATCH `/admin/problems/{slug}` | admin | list kèm version/synced_at; PATCH chỉ `{is_published}` |
| GET | `/admin/submissions` | admin | filter user/problem/verdict; admin xem code, verdict từng test |
| POST | `/admin/submissions/{id}/rejudge` | admin | re-enqueue (dùng khi SE) |

- `TestResultOut = {test_id, hidden, verdict, runtime_ms, output?: {columns, rows, truncated}, error?: string}` — `output`/`error` **chỉ có khi `hidden = false`**.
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
| Thời gian | `timeout_s` của đề (wall) + overhead khởi động (python: 2s; sql: 5s vì phải khởi động PostgreSQL) | worker kill container ⇒ **TLE**. Trong sql, `statement_timeout = timeout_s` còn trả TLE sớm hơn |
| Process | 64 | `--pids-limit 64` |
| FS | read-only root, `/tmp` tmpfs (python 64 MB; sql 192 MB vì chứa data dir PostgreSQL ~40 MB + dữ liệu test) | `--read-only --tmpfs /tmp:size=64m` (sql: `size=192m`) |
| User | non-root uid 10001 | `USER` trong Dockerfile + `--user 10001` + `--cap-drop ALL --security-opt no-new-privileges` |
| Mount | `/job` (code, tables.json) ro; `/data` (input của **1 test**) ro; `/out` rw tmpfs 16 MB | không bao giờ mount expected |
| Output | ≤ 10.000 dòng / 16 MB | vượt ⇒ RE `output_too_large` |
| Runtime | khuyến nghị gVisor `--runtime runsc` trên host worker | host worker chuyên dụng, không chạy service khác |

Contract sandbox: entrypoint `grader-run --type sql|python --job /job --data /data --out /out` (Excel: `node run.mjs` cùng tham số) ghi `/out/result.arrow` (hoặc `result.json` cho Excel: giá trị `target_cells`) và `/out/meta.json {status: ok|ce|re, error, runtime_ms}`.

Riêng từng loại:
- **SQL (PostgreSQL 16)**: image `sandboxes/sql` có sẵn một cluster đã `initdb` lúc build (`GRADER_PG_TEMPLATE`). Mỗi container: copy cluster vào `/tmp`, start PostgreSQL **chỉ Unix socket** (`listen_addresses=''`, fsync off), rồi `grader.runners.sql`:
  1. `guard` (theo dialect gốc) → `preprocess(sql, source_dialect)` → `guard` lại trên SQL PostgreSQL nếu có transpile. Lỗi ⇒ CE, chưa đụng DB.
  2. `CREATE DATABASE` scratch + `CREATE ROLE` learner (LOGIN, NOSUPERUSER, không quyền gì) tên ngẫu nhiên.
  3. Admin: `REVOKE ALL ... FROM PUBLIC`, tạo bảng theo `tables`, `COPY` CSV của test, `GRANT SELECT` các bảng đó cho learner; `ALTER ROLE learner SET temp_file_limit`.
  4. Kết nối bằng role learner với `default_transaction_read_only=on`, `statement_timeout=timeout_s`, chạy câu truy vấn **một lần dưới dạng prepared statement** (server từ chối nhiều statement), lấy tối đa 10.001 dòng.
  5. `DROP DATABASE ... WITH (FORCE)`, `DROP ROLE`; stop cluster khi process thoát.
  Map lỗi: syntax error (42601) ⇒ CE; `statement_timeout`/cancel (57014) ⇒ TLE; lỗi khác do câu truy vấn (cột không tồn tại, chia 0, cast sai, permission denied, ghi trong read-only) ⇒ RE; lỗi server/nạp dữ liệu ⇒ SE. Solution của tác giả luôn chạy như `postgres`.
  Ngoài sandbox (scripts, pytest, dev): cùng runner, server lấy từ `GRADER_PG_DSN` (service `grader-postgres`, chỉ dùng để chấm, không phải DB của app) hoặc cluster tạm nếu máy có PostgreSQL. Code tác giả là tin cậy nên chạy in-process được.
- **Python**: harness import code, gọi `solve(df)` với `df` load theo `tables`; kết quả phải là `pd.DataFrame`, sai kiểu ⇒ RE. SyntaxError ⇒ CE.
- **Excel**: `run.mjs` dựng sheet từ `template.json` + data test, gán công thức học viên vào ô cho phép, HyperFormula evaluate, xuất giá trị `target_cells`. Kiểm `required_functions` từ AST công thức (ở `grader.excel.compare`). Công thức không parse ⇒ CE.

## 8. Quy tắc bảo mật hidden data (checklist)

- [ ] Bucket tách đôi: API chỉ có credential **read-only `practice-public`**; worker có read `practice-grading`; chỉ CI sync có write cả hai.
- [ ] Pydantic schema của API không có field nào chứa `data_key`, `expected_key`, solution, hidden rows. Có test API kiểm OpenAPI không chứa các tên field cấm.
- [ ] `problems` không lưu solution; solution chỉ nằm trong Git private + chạy lúc sync.
- [ ] Sandbox không bao giờ nhận expected; so sánh chỉ ở worker.
- [ ] Test hidden: không lưu/trả output, stderr, error message, row count, diff. Chỉ trả `verdict` + `runtime_ms`.
- [ ] Log worker có `reason` chi tiết nhưng không ghi nội dung data; log không gửi ra frontend.
- [ ] Không network trong sandbox ⇒ không exfiltrate trực tiếp; rate limit submit (mặc định 5/phút, 1 job pending/đề/user) để hạn chế dò dữ liệu qua verdict/timing.
- [ ] `/admin/*` cũng không trả hidden data (admin xem đề trong Git).
- [ ] Frontend bundle không chứa data test nào ngoài visible lấy qua API.

## 9. Testing & CI (`.github/workflows/ci.yml`)

Job chạy trên mọi PR:
1. **lint**: `ruff`, `mypy` (packages/grader, apps/api, apps/worker); `eslint` + `tsc --noEmit` (apps/web).
2. **grader**: `pytest packages/grader/tests` — bắt buộc khi đổi bất kỳ file nào trong `packages/grader`, `apps/worker/worker/checkers`, `sandboxes/`. Gồm unit test compare/normalize (multiset, NULL, float tolerance, NUMERIC, tên cột), spec/loader (topic layout), guard (chặn `INSERT/COPY/SET`, `pg_read_file`, `set_config`, `dblink`, multi-statement), runner SQL trên PostgreSQL thật (read-only, permission denied, timeout) và **regression trên `problems/`**: mọi `solution` = AC, mọi `wrong_solutions/*` = WA. Job CI cần service `postgres:16` + `GRADER_PG_DSN` (hoặc cài PostgreSQL trên runner).
3. **validate_problems**: `python scripts/validate_problems.py problems/` (toàn bộ đề, chạy in-process, không DB/network).
4. **api**: pytest với Postgres service; `alembic upgrade head` trên DB trống + `alembic check` (autogenerate phải rỗng).
5. **openapi-types**: dump OpenAPI từ app → `openapi-typescript` → `git diff --exit-code apps/web/src/lib/api/types.ts`.
6. **sandbox-smoke**: build 3 image, chạy 1 đề mẫu mỗi loại qua `worker/sandbox.py` (kiểm TLE/MLE/network bị chặn).

Trên `main`: thêm job `sync` (§4.1) và build/push image.

## 10. Quy ước code

- Mỗi code block trong tài liệu/PR ghi path file ở dòng đầu (`# apps/api/app/routers/problems.py`).
- Code comment, docstring, tên biến: **tiếng Anh**. Nội dung học viên thấy (UI, đề, dataset, thông báo lỗi): **tiếng Anh**.
- Python: 3.12, uv workspace, ruff + mypy strict cho `grader`. TS: strict, không `any` cho dữ liệu API.
- Thay đổi DB ⇒ model + Alembic migration trong cùng PR.
- Thay đổi API ⇒ Pydantic schema (`apps/api/app/schemas/`) + regenerate `apps/web/src/lib/api/types.ts` (`pnpm --filter web gen:api`) trong cùng PR.
- Thay đổi checker ⇒ kèm pytest trong `packages/grader/tests`.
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
| `SANDBOX_IMAGE_SQL/PYTHON/EXCEL`, `SANDBOX_RUNTIME` | worker | image tag, `runsc`/`runc` |
| `WORKER_CONCURRENCY`, `GRADER_CACHE_DIR` | worker | số job song song, cache data theo version |
| `SQL_SOURCE_DIALECT` | worker/sandbox | `postgres` (mặc định) \| `bigquery` (transpile sang postgres) |
| `GRADER_PG_DSN` | scripts, pytest, dev | PostgreSQL dùng để chạy SQL ngoài sandbox (`grader-postgres`, port 5433). Trống ⇒ tự khởi động cluster tạm (Linux/macOS có PostgreSQL) |
| `GRADER_PG_TEMPLATE`, `GRADER_PG_BIN` | sandbox sql | cluster dựng sẵn để copy, thư mục binary PostgreSQL |
| `NEXT_PUBLIC_API_BASE_URL` | web | base URL API |

## 11. Open decisions

1. ~~Dialect SQL~~ — **đã chốt: PostgreSQL 16** cho đề, lời giải mẫu, sandbox và Run trên web (Run trên browser, nếu làm, dùng PGlite — PostgreSQL WASM — để cùng dialect). DuckDB bị bỏ hoàn toàn. `preprocess` vẫn giữ nhánh `bigquery` → transpile sang postgres cho khóa học sau này.
2. ~~Hiển thị expected output của test visible khi Run~~ — **đã chốt: cho phép**. Quy tắc Project chỉ cấm data/expected của test **hidden**; statement.md đã chứa ví dụ output visible.
3. **Python nhiều bảng input**: harness hiện là `solve(df)` (1 bảng). Đề cần nhiều bảng → `solve(df)` với dict hay `solve(**dfs)`? Chốt trước khi soạn đề Python đầu tiên.
4. **Format Excel** (`template.json`, cách đặt data vào sheet, `solution_formulas.json`, `target_cells`): chốt khi soạn đề Excel đầu tiên; checker/sandbox excel chưa implement trong MVP SQL.
5. **Excel live preview**: cho phép HyperFormula chạy ở browser trên data visible để phản hồi tức thì (không ảnh hưởng chấm) hay chỉ chấm server?
6. **Tối ưu container**: 1 container/test đơn giản, đúng TLE/MLE; nếu tải cao cân nhắc pool container hoặc 1 container/submission với limit per-test.
