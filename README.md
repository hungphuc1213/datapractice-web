# Web luyện tập SQL / Python / Excel có chấm tự động

Monorepo cho web luyện tập của trung tâm Data Analytics. **`architecture.md` là luật**: path, tên module, contract đều theo tài liệu đó. Muốn lệch → sửa `architecture.md` trước (PR riêng).

## Trạng thái các phase

| Phase | Nội dung | Trạng thái |
|---|---|---|
| 1 | `problems/` (3 topic, 13 đề SQL tiếng Anh, PostgreSQL), `packages/grader`, `scripts/validate_problems.py`, `scripts/sync_problems.py`, sandbox Dockerfiles, CI | **xong** |
| 2 | `apps/api` (FastAPI) + Alembic migrations, `sync_problems.py --db` (upsert Postgres) | **xong** (API đọc + auth + sync --db, CI xanh) — xem `apps/api/README.md` |
| 3 | `apps/worker` (arq) + `sandbox.py` (docker run), API nộp bài (`/api/submissions`), sandbox-smoke trong CI | **code xong, chờ test** — xem `apps/worker/README.md` |
| 4 | `apps/web` (Next.js 14): login, topic, danh sách đề, màn làm bài Run/Submit, lịch sử | **code xong, chờ chạy thử** — xem `apps/web/README.md` |

Chưa làm trong phase 1: chấm Excel (`grader/excel/compare.py` là stub, chờ Open decision #4), Python nhiều bảng input (Open decision #3), upsert DB.

## Cấu trúc repo (phase 1)

```
.
├── architecture.md                  # tài liệu kiến trúc bắt buộc
├── pyproject.toml                   # uv workspace (members: packages/grader) + cấu hình ruff
├── docker-compose.yml               # postgres (app), grader-postgres (chạy SQL khi dev), redis, minio (+ 2 bucket)
├── .env.example                     # env vars §10
├── .github/workflows/ci.yml         # lint, grader (pytest), validate_problems
├── packages/grader/                 # checker dùng chung (thuần Python)
│   ├── grader/
│   │   ├── spec.py  loader.py  verdict.py  io.py  normalize.py  compare.py
│   │   ├── local.py                 # grade_local()/compute_expected() cho scripts + tests
│   │   ├── runners/{sql,python}.py  # chạy code (sql = PostgreSQL; trong sandbox, hoặc in-process cho solution)
│   │   ├── sql/{guard,preprocess,pg_server}.py
│   │   ├── excel/compare.py         # stub
│   │   └── cli.py                   # entrypoint `grader-run` của sandbox
│   └── tests/
├── sandboxes/{sql,python}/Dockerfile
├── problems/                        # problem-as-code: problems/<topic>/<slug>/ (xem problems/README.md)
└── scripts/
    ├── validate_problems.py         # CI gate
    ├── sync_problems.py             # build artifact (+ upload bucket)
    └── authoring/gen_sql_datasets.py
```

## Cài đặt

Cần Python ≥ 3.11 (khuyến nghị 3.12). Chọn **một** trong hai cách: `uv` hoặc `venv + pip`.

### Windows (PowerShell)

Cách 1 — uv:

```powershell
# Cài uv (một lần)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

cd practice-sql
uv sync --all-packages          # tạo .venv, cài grader + nhóm dev (pytest, ruff, mypy, boto3)
uv run pytest packages/grader/tests -q
```

**PostgreSQL để chạy SQL (bắt buộc cho validate / sync / try_submission / test runner SQL):** trên Windows dùng Docker:

```powershell
copy .env.example .env
docker compose up -d grader-postgres            # PostgreSQL 16 chỉ dùng để chấm, port 5433, dữ liệu trong RAM
$env:GRADER_PG_DSN = "postgresql://grader:grader@localhost:5433/postgres"
```

Mỗi lần chạy, grader tự tạo rồi xóa một database + role tạm trên server này. Linux/macOS đã cài PostgreSQL 16 thì có thể bỏ trống `GRADER_PG_DSN`: grader tự khởi động một cluster tạm (không chạy được dưới quyền root).

Cách 2 — venv + pip:

```powershell
cd practice-sql
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1     # nếu bị chặn: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install --upgrade pip
pip install -e "packages/grader[dev]"
# thêm boto3 nếu cần upload bucket:
pip install -e "packages/grader[dev,sync]"
```

Lưu ý Windows: repo có `.gitattributes` ép LF. Nếu đã clone trước khi có file này, chạy `git add --renormalize .` — version của đề là sha256 trên **byte** của file, CRLF sẽ cho version khác CI.

### Linux / macOS

```bash
# uv
curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync --all-packages
uv run pytest packages/grader/tests -q

# hoặc venv + pip
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e "packages/grader[dev]"
```

## Lệnh thường dùng

(Nếu dùng uv thì thêm `uv run` phía trước; nếu dùng venv thì activate trước.)

```bash
# Test checker (unit + regression trên problems/)
pytest packages/grader/tests -q

# Lint
ruff check .
ruff format --check .

# Validate toàn bộ đề (CI gate): schema, cấu trúc file, CSV khớp `tables`,
# guard SQL, solution = AC, mọi wrong_solutions = WA
python scripts/validate_problems.py problems/
python scripts/validate_problems.py problems/ --only sql-011-top3-spenders-rank -v

# Chấm thử 1 file SQL như platform (cần GRADER_PG_DSN hoặc PostgreSQL local)
python scripts/try_submission.py problems/subqueries-and-ctes/sql-011-top3-spenders-rank my_answer.sql

# Build artifact local vào build/ (idempotent: version đã build thì skip)
python scripts/sync_problems.py problems/ --out build/
python scripts/sync_problems.py problems/ --out build/ --force          # build lại hết

# Build + upload lên 2 bucket (đọc env §10, xem .env.example)
python scripts/sync_problems.py problems/ --out build/ --upload

# Chạy sandbox thủ công (sau khi build image)
docker build -f sandboxes/sql/Dockerfile -t practice-sandbox-sql .
docker run --rm --network none --read-only --tmpfs /tmp:size=192m --tmpfs /out \
  -v "$PWD/job:/job:ro" -v "$PWD/problems/joins-and-unions/sql-001-revenue-by-category/data/visible:/data:ro" \
  practice-sandbox-sql
```

PowerShell tương đương cho lệnh cuối: thay `\` bằng backtick `` ` `` và `$PWD` bằng `${PWD}`.

`--allow-missing-engines` của `validate_problems.py` chỉ dùng trên máy chưa có sqlglot/psycopg/PostgreSQL (các check cần engine sẽ thành `skip`). **CI không dùng cờ này.**

## Hạ tầng local

```bash
cp .env.example .env
docker compose up -d        # postgres :5432 (app), grader-postgres :5433, redis :6379, minio :9000 (console :9001)
```

`minio-init` tự tạo bucket `practice-public` và `practice-grading`. Service api/web/worker sẽ được thêm vào `docker-compose.yml` ở các phase sau.

## Output của `sync_problems.py`

```
build/
├── manifest.json                                   # topics + metadata từng đề (input cho upsert DB ở phase 2)
├── practice-public/problems/<slug>/<version>/visible/{<table>.csv, expected.csv}
└── practice-grading/problems/<slug>/<version>/tests/<test_id>/{input/<table>.csv, expected.arrow}
```

`version` = 12 ký tự đầu của sha256 (đường dẫn tương đối đã sort + nội dung) của thư mục đề. `--db` hiện báo lỗi "chưa hỗ trợ": bảng `problems`/`problem_tests` sẽ do `apps/api` + Alembic tạo ở phase 2.

## Quy tắc khi đóng góp

- Code comment, docstring: tiếng Anh. Mọi thứ học viên nhìn thấy (đề, dataset, thông báo lỗi, UI): tiếng Anh.
- Đổi checker (`packages/grader`) ⇒ kèm pytest trong `packages/grader/tests`.
- Không đưa data/expected của test hidden ra ngoài bucket `practice-grading` dưới mọi hình thức.
