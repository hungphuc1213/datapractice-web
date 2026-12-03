# scripts/authoring/gen_git_course.py
"""Generate the Git for Data Analysts course (course `git`, topics 1101-1106, decision 2026-12-01):
topic.yaml + git problems (git-TNN). Lessons are written by hand; quizzes by gen_git_quizzes.py.

Each problem: problem.yaml (checker.git), statement(.vi).md, editorial(.vi).md, starter.sh, solution.sh,
wrong_solutions/*.sh (with `# Bug:` / `# Bug (vi):` notes) and data/<test>/setup.csv: the shell steps that
build the starting repository of that test. Test cases differ in file contents, commit messages and extra
files, so the commands must use git, not copy values. `--check` grades the solution and the wrong solutions
in-process (needs git) before writing.

Run from the repo root:  python scripts/authoring/gen_git_course.py [problems_root] [--check]
"""

from __future__ import annotations

import csv
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
ROOT = Path(ARGS[0]) if ARGS else Path(__file__).resolve().parents[2] / "problems"
CHECK = "--check" in sys.argv

COURSE_EN, COURSE_VI = "Git for Data Analysts", "Git cho Data Analyst"
DIFF_VI = {"easy": "dễ", "medium": "trung bình", "hard": "khó"}

TOPICS = {
    "git-basics": (1101, "Git Basics: Repository, Commit & History", "Git cơ bản: repository, commit & lịch sử",
                   "Repository, working tree, staging area and commits; git status, add, commit, log, diff and .gitignore.",
                   "Repository, working tree, staging area và commit; git status, add, commit, log, diff và .gitignore."),
    "git-undo-changes": (1102, "Undoing Changes: restore, reset, revert & amend", "Hoàn tác thay đổi: restore, reset, revert & amend",
                         "Unstage and discard changes, fix the last commit, reset vs revert, and when each one is safe.",
                         "Bỏ stage và hủy thay đổi, sửa commit gần nhất, reset và revert, khi nào dùng cách nào cho an toàn."),
    "git-branching": (1103, "Working with Branches", "Làm việc với nhánh (branch)",
                      "Create, switch, rename and delete branches; HEAD; fast-forward merges and branch naming.",
                      "Tạo, chuyển, đổi tên và xóa nhánh; HEAD; fast-forward merge và quy ước đặt tên nhánh."),
    "git-merging-conflicts": (1104, "Merging & Resolving Conflicts", "Merge & xử lý conflict",
                              "Merge commits vs fast-forward, reading conflict markers, ours / theirs, finishing or aborting a merge.",
                              "Merge commit và fast-forward, đọc conflict marker, ours / theirs, hoàn tất hoặc hủy merge."),
    "git-remote": (1105, "Remote Repositories: push, pull & fetch", "Remote repository: push, pull & fetch",
                   "origin, clone, push with upstream, fetch vs pull, pull --rebase and keeping a shared branch linear.",
                   "origin, clone, push kèm upstream, fetch và pull, pull --rebase và giữ lịch sử nhánh chung tuyến tính."),
    "git-history-tools": (1106, "Rebase, Stash, Cherry-pick & Tags", "Rebase, stash, cherry-pick & tag",
                          "Park work with stash, copy one commit with cherry-pick, rebase a feature branch and tag a release.",
                          "Cất tạm thay đổi bằng stash, chép một commit bằng cherry-pick, rebase nhánh feature và gắn tag phát hành."),
}

CHECK_DOC = {
    "head": ("current branch", "nhánh hiện tại"),
    "branches": ("local branches", "các nhánh local"),
    "tags": ("tags", "các tag"),
    "status": ("`git status --porcelain` lines (`clean` when nothing is left)", "các dòng `git status --porcelain` (`clean` khi không còn gì)"),
    "stash": ("number of stash entries", "số mục trong stash"),
    "worktree": ("files of the working folder with their content", "các file trong thư mục làm việc kèm nội dung"),
    "log": ("commit messages on `{arg}` (first parent, newest first)", "commit message trên `{arg}` (first parent, mới nhất trước)"),
    "files": ("files committed in `{arg}` with their content", "các file đã commit trong `{arg}` kèm nội dung"),
    "parents": ("number of parents of the commit `{arg}` points to (2 = merge commit)", "số parent của commit mà `{arg}` trỏ tới (2 = merge commit)"),
    "merged": ("branches already contained in `{arg}`", "các nhánh đã nằm trong `{arg}`"),
    "remote": ("commit messages of `{arg}` on origin", "commit message của `{arg}` trên origin"),
    "upstream": ("upstream (tracking branch) of `{arg}`", "upstream (nhánh theo dõi) của `{arg}`"),
    "file": ("content of `{arg}` in the working folder", "nội dung của `{arg}` trong thư mục làm việc"),
    "config": ("value of the setting `{arg}`", "giá trị của thiết lập `{arg}`"),
}


def col(check: str) -> str:
    import re

    name = re.sub(r"[^a-z0-9]+", "_", check.lower()).strip("_")
    return name if name[:1].isalpha() else f"c_{name}"


@dataclass
class Wrong:
    name: str
    code: str
    bug: str
    bug_vi: str


@dataclass
class Problem:
    topic: str
    slug: str
    title: str
    title_vi: str
    difficulty: str
    tags: list[str]
    context: str
    context_vi: str
    start: str  # markdown: starting repository (Test case 1 wording)
    start_vi: str
    requirements: list[str]
    requirements_vi: list[str]
    checks: list[str]
    setups: dict[str, list[str]]  # test id -> setup steps (visible, sample_2, hidden_1)
    solution: str
    wrongs: list[Wrong]
    approach: list[str]
    approach_vi: list[str]
    notes: list[str] = field(default_factory=list)
    notes_vi: list[str] = field(default_factory=list)


def repo(*files: tuple[str, str], msg: str = "Initial commit") -> list[str]:
    """git init + files + first commit."""
    steps = ["git init -q -b main"]
    for path, content in files:
        steps.append(write(path, content))
    steps += ["git add -A", f"git commit -q -m {sh(msg)}"]
    return steps


def sh(text: str) -> str:
    return "'" + text.replace("'", "'\"'\"'") + "'"


def write(path: str, content: str) -> str:
    folder = path.rsplit("/", 1)[0] if "/" in path else ""
    prefix = f"mkdir -p {sh(folder)} && " if folder else ""
    return f"{prefix}printf '%s\\n' {' '.join(sh(line) for line in content.split(chr(10)))} > {sh(path)}"


def commit(path: str, content: str, msg: str) -> list[str]:
    return [write(path, content), f"git add {sh(path)}", f"git commit -q -m {sh(msg)}"]


def remote_steps() -> list[str]:
    return ["git init -q --bare ../remote.git", "git remote add origin ../remote.git", "git push -q -u origin main"]


def teammate(path: str, content: str, msg: str) -> list[str]:
    """Another developer clones origin, commits on main and pushes."""
    return [
        "git clone -q ../remote.git ../teammate",
        f"cd ../teammate && {write(path, content)} && git add {sh(path)} && "
        f"git -c user.name=Teammate -c user.email=mate@lydata.local commit -q -m {sh(msg)} && git push -q origin main",
    ]


P: list[Problem] = []

# =============================================================== topic 1: basics
def _p101(report: str, readme: str, scratch: str) -> list[str]:
    return ["git init -q -b main", write("report.sql", report), write("README.md", readme), write(scratch, "temp notes, do not commit")]


P.append(Problem(
    "git-basics", "git-101-first-commit", "Your First Commit", "Commit đầu tiên", "easy", ["add", "commit", "status"],
    "You start versioning the SQL reports of the analytics team. The folder already has a report and a README, plus a scratch file you do not want in the history.",
    "Bạn bắt đầu quản lý phiên bản cho các báo cáo SQL của team analytics. Thư mục đã có một file báo cáo và README, cùng một file nháp mà bạn không muốn đưa vào lịch sử.",
    "An initialised repository on `main` with no commit yet and three untracked files: `report.sql`, `README.md` and a scratch file (`scratch.txt` in Test case 1).",
    "Một repository đã `git init` trên nhánh `main`, chưa có commit nào, với ba file untracked: `report.sql`, `README.md` và một file nháp (`scratch.txt` ở Test case 1).",
    ["Stage only `report.sql` and `README.md`.", "Commit them with the message `Add revenue report`.", "Leave the scratch file untracked."],
    ["Chỉ stage `report.sql` và `README.md`.", "Commit với message `Add revenue report`.", "Để file nháp ở trạng thái untracked."],
    ["log:main", "files:main", "status"],
    {
        "visible": _p101("SELECT SUM(amount) AS revenue FROM orders;", "# Revenue report", "scratch.txt"),
        "sample_2": _p101("SELECT region, SUM(amount) FROM orders GROUP BY region;", "# Regional revenue", "todo.txt"),
        "hidden_1": _p101("SELECT COUNT(*) FROM orders;", "# Order count", "draft.md"),
    },
    "git add report.sql README.md\ngit commit -m \"Add revenue report\"\n",
    [Wrong("add_all", "git add .\ngit commit -m \"Add revenue report\"\n", "stages everything with `git add .`, so the scratch file is committed too",
           "stage tất cả bằng `git add .`, nên file nháp cũng bị commit"),
     Wrong("only_report", "git add report.sql\ngit commit -m \"Add revenue report\"\n", "forgets to stage README.md",
           "quên stage README.md")],
    ["`git add <file> <file>` stages exactly the files you name.", "`git commit -m \"...\"` records the staged snapshot.", "`git status` before committing shows what will be included."],
    ["`git add <file> <file>` chỉ stage đúng các file bạn liệt kê.", "`git commit -m \"...\"` ghi lại snapshot đã stage.", "Chạy `git status` trước khi commit để xem những gì sẽ được đưa vào."],
))


def _p102(report: str) -> list[str]:
    return repo(("report.sql", report), ("README.md", "# Reports"), msg="Add revenue report")


P.append(Problem(
    "git-basics", "git-102-commit-a-change", "Commit a Change", "Commit một thay đổi", "easy", ["commit", "diff"],
    "Your manager reviewed `report.sql`. You add a review note at the end of the file and record the change.",
    "Quản lý đã review `report.sql`. Bạn thêm một dòng ghi chú review vào cuối file và ghi lại thay đổi.",
    "`main` has one commit containing `report.sql` and `README.md`; the working tree is clean.",
    "`main` có một commit gồm `report.sql` và `README.md`; working tree sạch.",
    ["Append the line `-- reviewed by finance` to the end of `report.sql` (keep the existing lines).",
     "Commit only that change with the message `Mark report as reviewed`.", "The working tree must be clean afterwards."],
    ["Thêm dòng `-- reviewed by finance` vào cuối `report.sql` (giữ nguyên các dòng cũ).",
     "Commit đúng thay đổi đó với message `Mark report as reviewed`.", "Sau đó working tree phải sạch."],
    ["log:main", "file:report.sql", "status"],
    {
        "visible": _p102("SELECT SUM(amount) AS revenue FROM orders;"),
        "sample_2": _p102("SELECT month, SUM(amount) FROM orders GROUP BY month;"),
        "hidden_1": _p102("SELECT AVG(amount) FROM orders;"),
    },
    "echo \"-- reviewed by finance\" >> report.sql\ngit add report.sql\ngit commit -m \"Mark report as reviewed\"\n",
    [Wrong("overwrite", "echo \"-- reviewed by finance\" > report.sql\ngit add report.sql\ngit commit -m \"Mark report as reviewed\"\n",
           "uses `>` instead of `>>`, which replaces the whole file instead of appending",
           "dùng `>` thay vì `>>`, nên ghi đè cả file thay vì thêm vào cuối"),
     Wrong("never_committed", "echo \"-- reviewed by finance\" >> report.sql\ngit add report.sql\n",
           "stages the change but never runs `git commit`, so the history does not change",
           "stage thay đổi nhưng không chạy `git commit`, nên lịch sử không thay đổi")],
    ["`echo text >> file` appends a line; `>` would overwrite the file.", "Stage the modified file with `git add`, then commit.", "`git diff` (before staging) shows the line you added."],
    ["`echo nội dung >> file` thêm một dòng vào cuối; `>` sẽ ghi đè cả file.", "Stage file đã sửa bằng `git add`, rồi commit.", "`git diff` (trước khi stage) cho thấy dòng bạn vừa thêm."],
))


def _p103(extra_csv: str, query: str) -> list[str]:
    return repo(("query.sql", query), msg="Add sales query") + [
        write("data/raw_sales.csv", "id,amount\n1,100"), write(extra_csv, "id,amount\n2,250"), write(".env", "DB_PASSWORD=secret"),
    ]


P.append(Problem(
    "git-basics", "git-103-gitignore", "Keep Data and Secrets out of Git", "Không đưa dữ liệu và secret vào Git", "medium", [".gitignore", "status"],
    "Data exports and the database password must never be committed. You add a `.gitignore` so git stops showing them.",
    "File dữ liệu xuất ra và mật khẩu database không bao giờ được commit. Bạn thêm `.gitignore` để git không hiển thị chúng nữa.",
    "`main` has one commit (`query.sql`). Untracked: `data/raw_sales.csv`, another CSV export in the root folder (`export.csv` in Test case 1) and `.env`.",
    "`main` có một commit (`query.sql`). Untracked: `data/raw_sales.csv`, một file CSV khác ở thư mục gốc (`export.csv` ở Test case 1) và `.env`.",
    ["Create `.gitignore` with exactly two lines: `*.csv` then `.env`.", "Commit only `.gitignore`, with the message `Ignore data files and secrets`.",
     "`git status` must then be clean: no CSV file and no `.env` is committed or shown."],
    ["Tạo `.gitignore` gồm đúng hai dòng: `*.csv` rồi `.env`.", "Chỉ commit `.gitignore`, với message `Ignore data files and secrets`.",
     "Sau đó `git status` phải sạch: không file CSV và `.env` nào bị commit hay hiển thị."],
    ["log:main", "files:main", "status"],
    {"visible": _p103("export.csv", "SELECT * FROM sales;"), "sample_2": _p103("weekly_export.csv", "SELECT week, SUM(amount) FROM sales GROUP BY week;"),
     "hidden_1": _p103("q3_orders.csv", "SELECT * FROM orders WHERE quarter = 3;")},
    "echo \"*.csv\" > .gitignore\necho \".env\" >> .gitignore\ngit add .gitignore\ngit commit -m \"Ignore data files and secrets\"\n",
    [Wrong("add_all_first", "git add .\necho \"*.csv\" > .gitignore\necho \".env\" >> .gitignore\ngit add .gitignore\ngit commit -m \"Ignore data files and secrets\"\n",
           "runs `git add .` before writing .gitignore: the CSV files and .env are staged and committed anyway",
           "chạy `git add .` trước khi viết .gitignore: các file CSV và .env vẫn bị stage và commit"),
     Wrong("only_csv", "echo \"*.csv\" > .gitignore\ngit add .gitignore\ngit commit -m \"Ignore data files and secrets\"\n",
           "ignores CSV files but forgets `.env`, so the secret file stays visible",
           "bỏ qua file CSV nhưng quên `.env`, nên file secret vẫn hiện ra")],
    ["Write the patterns with `echo ... > .gitignore` (first line) and `>>` (next lines).", "`*.csv` matches CSV files in every folder.",
     ".gitignore only affects untracked files: write it before staging anything else."],
    ["Viết các pattern bằng `echo ... > .gitignore` (dòng đầu) và `>>` (các dòng sau).", "`*.csv` khớp file CSV ở mọi thư mục.",
     ".gitignore chỉ có tác dụng với file untracked: hãy viết nó trước khi stage bất cứ thứ gì khác."],
))

# =============================================================== topic 2: undo
def _p201(cfg: str) -> list[str]:
    return repo(("README.md", "# Pipeline"), msg="Initial commit") + [
        write("pipeline.yml", cfg), write("secrets.env", "API_KEY=abc123"), "git add pipeline.yml secrets.env",
    ]


P.append(Problem(
    "git-undo-changes", "git-201-unstage-a-file", "Unstage a File", "Bỏ stage một file", "easy", ["restore", "staging"],
    "You ran `git add` on the pipeline config, but `secrets.env` slipped into the staging area too. It must not be committed.",
    "Bạn đã `git add` file cấu hình pipeline, nhưng `secrets.env` cũng lọt vào staging area. File này không được commit.",
    "`main` has one commit. `pipeline.yml` and `secrets.env` are both staged.",
    "`main` có một commit. `pipeline.yml` và `secrets.env` đều đang được stage.",
    ["Remove `secrets.env` from the staging area but keep the file on disk.", "Commit `pipeline.yml` with the message `Add pipeline config`.",
     "`secrets.env` stays untracked."],
    ["Đưa `secrets.env` ra khỏi staging area nhưng giữ file trên ổ đĩa.", "Commit `pipeline.yml` với message `Add pipeline config`.",
     "`secrets.env` vẫn ở trạng thái untracked."],
    ["log:main", "files:main", "status", "file:secrets.env"],
    {"visible": _p201("schedule: daily"), "sample_2": _p201("schedule: hourly"), "hidden_1": _p201("schedule: weekly")},
    "git restore --staged secrets.env\ngit commit -m \"Add pipeline config\"\n",
    [Wrong("deleted", "git rm -f secrets.env\ngit commit -m \"Add pipeline config\"\n", "deletes secrets.env from disk instead of only unstaging it",
           "xóa luôn secrets.env khỏi ổ đĩa thay vì chỉ bỏ stage"),
     Wrong("commit_all", "git commit -m \"Add pipeline config\"\n", "commits without unstaging, so the secret file enters the history",
           "commit mà không bỏ stage, nên file secret đi vào lịch sử")],
    ["`git restore --staged <file>` moves the file out of the staging area; the content on disk is unchanged.", "Then commit what is still staged."],
    ["`git restore --staged <file>` đưa file ra khỏi staging area; nội dung trên ổ đĩa không đổi.", "Sau đó commit phần còn lại đang được stage."],
    ["`git reset HEAD <file>` does the same as `git restore --staged <file>` (older syntax)."],
    ["`git reset HEAD <file>` làm việc giống `git restore --staged <file>` (cú pháp cũ)."],
))


def _p202(report: str) -> list[str]:
    return repo(("README.md", "# Monthly KPIs"), msg="Initial commit") + [
        write("monthly.sql", report), "git add monthly.sql", "git commit -q -m 'Add montly report'", write("chart.sql", "SELECT month, revenue FROM monthly;"),
    ]


P.append(Problem(
    "git-undo-changes", "git-202-amend-last-commit", "Fix the Last Commit", "Sửa commit gần nhất", "easy", ["amend", "commit"],
    "You just committed the monthly report with a typo in the message and forgot to include the chart query. Nothing has been pushed yet.",
    "Bạn vừa commit báo cáo tháng nhưng message bị sai chính tả và quên đưa file query biểu đồ vào. Chưa push lên đâu cả.",
    "`main` has two commits; the last one is `Add montly report`. `chart.sql` is untracked.",
    "`main` có hai commit; commit cuối là `Add montly report`. `chart.sql` đang untracked.",
    ["Add `chart.sql` to the last commit instead of creating a new commit.", "Change the message of that commit to `Add monthly report`.",
     "`main` still has exactly two commits."],
    ["Đưa `chart.sql` vào commit gần nhất thay vì tạo commit mới.", "Đổi message của commit đó thành `Add monthly report`.",
     "`main` vẫn có đúng hai commit."],
    ["log:main", "files:main", "status"],
    {"visible": _p202("SELECT month, SUM(amount) AS revenue FROM orders GROUP BY month;"),
     "sample_2": _p202("SELECT month, COUNT(*) AS orders FROM orders GROUP BY month;"),
     "hidden_1": _p202("SELECT month, AVG(amount) AS aov FROM orders GROUP BY month;")},
    "git add chart.sql\ngit commit --amend -m \"Add monthly report\"\n",
    [Wrong("new_commit", "git add chart.sql\ngit commit -m \"Add monthly report\"\n", "creates a third commit instead of amending the last one",
           "tạo commit thứ ba thay vì amend commit gần nhất"),
     Wrong("message_only", "git commit --amend -m \"Add monthly report\"\n", "fixes the message but forgets to stage chart.sql before amending",
           "sửa message nhưng quên stage chart.sql trước khi amend")],
    ["Stage the forgotten file first: `git add chart.sql`.", "`git commit --amend -m \"...\"` replaces the last commit with the staged snapshot and the new message."],
    ["Stage file bị quên trước: `git add chart.sql`.", "`git commit --amend -m \"...\"` thay commit gần nhất bằng snapshot đã stage và message mới."],
    ["Amend only commits that are not pushed yet: it rewrites history."], ["Chỉ amend commit chưa push: lệnh này viết lại lịch sử."],
))


def _p203(v1: str, v2: str, v3: str, subj: str) -> list[str]:
    return repo(("revenue.sql", v1), msg="Add revenue query") + commit("revenue.sql", v2, subj) + commit("README.md", v3, "Document the revenue query")


P.append(Problem(
    "git-undo-changes", "git-203-revert-a-commit", "Revert a Shared Commit", "Revert một commit đã chia sẻ", "medium", ["revert", "reset"],
    "The second commit on `main` changed the revenue formula and broke the dashboard. `main` is shared with the team, so history must not be rewritten.",
    "Commit thứ hai trên `main` đã đổi công thức doanh thu và làm hỏng dashboard. `main` đang được cả team dùng chung, nên không được viết lại lịch sử.",
    "`main` has three commits: `Add revenue query`, a commit that changes `revenue.sql`, then `Document the revenue query`.",
    "`main` có ba commit: `Add revenue query`, một commit sửa `revenue.sql`, rồi `Document the revenue query`.",
    ["Undo the changes of the second commit (the one before the last) with a new commit, using git's default revert message.",
     "Keep the last commit (the README change).", "Do not remove or rewrite any existing commit."],
    ["Hoàn tác thay đổi của commit thứ hai (commit ngay trước commit cuối) bằng một commit mới, dùng message revert mặc định của git.",
     "Giữ commit cuối cùng (thay đổi README).", "Không xóa hay viết lại commit nào đã có."],
    ["log:main", "file:revenue.sql", "file:README.md", "status"],
    {"visible": _p203("SELECT SUM(amount) FROM orders WHERE status = 'paid';", "SELECT SUM(amount) FROM orders;", "Revenue counts paid orders.", "Count all orders in revenue"),
     "sample_2": _p203("SELECT SUM(net_amount) FROM orders;", "SELECT SUM(gross_amount) FROM orders;", "Revenue uses net amount.", "Switch revenue to gross amount"),
     "hidden_1": _p203("SELECT SUM(amount) - SUM(refund) FROM orders;", "SELECT SUM(amount) FROM orders;", "Revenue is net of refunds.", "Ignore refunds in revenue")},
    "git revert --no-edit HEAD~1\n",
    [Wrong("reset_hard", "git reset --hard HEAD~2\n", "uses `git reset --hard`, which deletes the last two commits from history instead of adding a revert commit",
           "dùng `git reset --hard`, xóa luôn hai commit cuối khỏi lịch sử thay vì thêm một commit revert"),
     Wrong("revert_last", "git revert --no-edit HEAD\n", "reverts the last commit (README) instead of the one before it",
           "revert commit cuối (README) thay vì commit ngay trước nó")],
    ["`HEAD~1` is the commit before the last one.", "`git revert --no-edit HEAD~1` adds a commit that undoes it, with the default message `Revert \"...\"`.",
     "Revert keeps history intact, so it is safe on shared branches; `reset` rewrites it."],
    ["`HEAD~1` là commit ngay trước commit cuối.", "`git revert --no-edit HEAD~1` thêm một commit hoàn tác nó, với message mặc định `Revert \"...\"`.",
     "Revert giữ nguyên lịch sử nên an toàn trên nhánh dùng chung; `reset` thì viết lại lịch sử."],
))

# =============================================================== topic 3: branches
def _p301(base: str, msg: str) -> list[str]:
    return repo(("kpi.sql", base), msg=msg)


P.append(Problem(
    "git-branching", "git-301-feature-branch", "Work on a Feature Branch", "Làm việc trên nhánh feature", "easy", ["branch", "switch"],
    "You start a churn report. Team rule: new work goes on its own branch, never directly on `main`.",
    "Bạn bắt đầu làm báo cáo churn. Quy tắc của team: việc mới làm trên nhánh riêng, không bao giờ làm trực tiếp trên `main`.",
    "`main` has one commit (`kpi.sql`).",
    "`main` có một commit (`kpi.sql`).",
    ["Create the branch `feature/churn-report` from `main` and switch to it.",
     "Create `churn.sql` containing `SELECT * FROM churned_users;` and commit it with the message `Add churn report`.",
     "Switch back to `main` at the end; `main` must not contain the new commit."],
    ["Tạo nhánh `feature/churn-report` từ `main` và chuyển sang nhánh đó.",
     "Tạo `churn.sql` với nội dung `SELECT * FROM churned_users;` và commit với message `Add churn report`.",
     "Cuối cùng chuyển về `main`; `main` không được chứa commit mới."],
    ["head", "branches", "log:feature/churn-report", "log:main"],
    {"visible": _p301("SELECT COUNT(*) FROM users;", "Add user KPI"), "sample_2": _p301("SELECT COUNT(*) FROM orders;", "Add order KPI"),
     "hidden_1": _p301("SELECT SUM(amount) FROM payments;", "Add payment KPI")},
    "git switch -c feature/churn-report\necho \"SELECT * FROM churned_users;\" > churn.sql\ngit add churn.sql\ngit commit -m \"Add churn report\"\ngit switch main\n",
    [Wrong("on_main", "echo \"SELECT * FROM churned_users;\" > churn.sql\ngit add churn.sql\ngit commit -m \"Add churn report\"\ngit branch feature/churn-report\n",
           "commits on main first and creates the branch afterwards, so main contains the new commit",
           "commit trên main trước rồi mới tạo nhánh, nên main chứa luôn commit mới"),
     Wrong("stay_on_branch", "git switch -c feature/churn-report\necho \"SELECT * FROM churned_users;\" > churn.sql\ngit add churn.sql\ngit commit -m \"Add churn report\"\n",
           "does the work correctly but does not switch back to main", "làm đúng nhưng không chuyển về main")],
    ["`git switch -c <name>` creates a branch at the current commit and moves HEAD to it.", "Commits now go to the new branch only.", "`git switch main` moves back."],
    ["`git switch -c <tên>` tạo nhánh tại commit hiện tại và chuyển HEAD sang nhánh đó.", "Từ đây commit chỉ đi vào nhánh mới.", "`git switch main` để quay lại."],
    ["`git checkout -b <name>` is the older equivalent of `git switch -c <name>`."], ["`git checkout -b <tên>` là cách viết cũ tương đương `git switch -c <tên>`."],
))


def _p302(fix_msg: str, exp_msg: str) -> list[str]:
    return repo(("dashboard.sql", "SELECT * FROM kpi_daily;"), msg="Add dashboard query") + [
        "git switch -q -c old-experiment", *commit("experiment.sql", "SELECT 1;", exp_msg), "git switch -q main", "git merge -q --no-edit old-experiment",
        "git switch -q -c fix-typo", *commit("dashboard.sql", "SELECT * FROM kpi_daily ORDER BY day;", fix_msg), "git switch -q main",
    ]


P.append(Problem(
    "git-branching", "git-302-rename-and-delete-branches", "Rename and Clean Up Branches", "Đổi tên và dọn dẹp nhánh", "medium", ["branch"],
    "The team adopted a naming convention (`fix/...`, `feature/...`). Your repository still has an old branch name and a branch that was already merged.",
    "Team vừa áp dụng quy ước đặt tên nhánh (`fix/...`, `feature/...`). Repository của bạn vẫn còn một nhánh tên cũ và một nhánh đã được merge.",
    "Branches: `main` (checked out), `fix-typo` (one unmerged commit) and `old-experiment` (already merged into `main`).",
    "Các nhánh: `main` (đang đứng), `fix-typo` (một commit chưa merge) và `old-experiment` (đã merge vào `main`).",
    ["Rename `fix-typo` to `fix/dashboard-typo` (its commit must be kept).", "Delete `old-experiment` with the safe delete option.", "Stay on `main`."],
    ["Đổi tên `fix-typo` thành `fix/dashboard-typo` (giữ nguyên commit của nó).", "Xóa `old-experiment` bằng tùy chọn xóa an toàn.", "Vẫn đứng ở `main`."],
    ["head", "branches", "log:fix/dashboard-typo"],
    {"visible": _p302("Sort dashboard by day", "Try a new KPI"), "sample_2": _p302("Fix dashboard column name", "Test weekly grain"),
     "hidden_1": _p302("Fix dashboard filter", "Prototype cohort view")},
    "git branch -m fix-typo fix/dashboard-typo\ngit branch -d old-experiment\n",
    [Wrong("new_branch", "git branch fix/dashboard-typo main\ngit branch -d old-experiment\n",
           "creates a new branch from main instead of renaming: the fix commit is not on it and fix-typo still exists",
           "tạo nhánh mới từ main thay vì đổi tên: nhánh mới không có commit sửa lỗi và fix-typo vẫn còn"),
     Wrong("keep_old", "git branch -m fix-typo fix/dashboard-typo\n", "renames correctly but does not delete old-experiment",
           "đổi tên đúng nhưng không xóa old-experiment")],
    ["`git branch -m <old> <new>` renames a branch; its commits stay.", "`git branch -d <name>` deletes a branch only if it is merged (safe); `-D` would force it."],
    ["`git branch -m <cũ> <mới>` đổi tên nhánh; các commit giữ nguyên.", "`git branch -d <tên>` chỉ xóa nhánh đã merge (an toàn); `-D` thì xóa cưỡng bức."],
))


def _p303(msg1: str, msg2: str) -> list[str]:
    return repo(("etl.sql", "SELECT * FROM staging;"), msg="Add ETL query") + [
        "git switch -q -c feature/dedupe", *commit("dedupe.sql", "SELECT DISTINCT * FROM staging;", msg1),
        *commit("tests.sql", "SELECT COUNT(*) FROM staging;", msg2), "git switch -q main",
    ]


P.append(Problem(
    "git-branching", "git-303-fast-forward-merge", "Fast-forward a Finished Branch", "Fast-forward một nhánh đã hoàn thành", "medium", ["merge", "fast-forward"],
    "`feature/dedupe` is finished and `main` has not moved since the branch was created. The team wants a linear history here, then the branch removed.",
    "`feature/dedupe` đã xong và `main` chưa thay đổi kể từ lúc tạo nhánh. Team muốn lịch sử tuyến tính ở đây, rồi xóa nhánh đi.",
    "`main` has one commit; `feature/dedupe` has two more commits on top of it. You are on `main`.",
    "`main` có một commit; `feature/dedupe` có thêm hai commit nối tiếp. Bạn đang đứng ở `main`.",
    ["Bring the two commits of `feature/dedupe` into `main` as a fast-forward (no merge commit).", "Delete `feature/dedupe` afterwards.", "Stay on `main`."],
    ["Đưa hai commit của `feature/dedupe` vào `main` theo kiểu fast-forward (không tạo merge commit).", "Sau đó xóa `feature/dedupe`.", "Vẫn đứng ở `main`."],
    ["head", "branches", "log:main", "parents:main"],
    {"visible": _p303("Remove duplicate rows", "Add row count check"), "sample_2": _p303("Deduplicate by order id", "Check totals"),
     "hidden_1": _p303("Drop exact duplicates", "Add null checks")},
    "git merge --ff-only feature/dedupe\ngit branch -d feature/dedupe\n",
    [Wrong("no_ff", "git merge --no-ff --no-edit feature/dedupe\ngit branch -d feature/dedupe\n", "uses `--no-ff`, which creates a merge commit instead of fast-forwarding",
           "dùng `--no-ff`, tạo merge commit thay vì fast-forward"),
     Wrong("delete_unmerged", "git branch -D feature/dedupe\n", "force-deletes the branch without merging it: its commits are lost",
           "xóa cưỡng bức nhánh mà không merge: các commit của nó bị mất")],
    ["When `main` has not moved, `git merge feature/dedupe` just moves `main` forward.", "`--ff-only` makes git refuse anything but a fast-forward.", "Then `git branch -d` deletes the merged branch."],
    ["Khi `main` chưa thay đổi, `git merge feature/dedupe` chỉ việc dời `main` lên phía trước.", "`--ff-only` buộc git chỉ chấp nhận fast-forward.", "Sau đó `git branch -d` xóa nhánh đã merge."],
))

# =============================================================== topic 4: merging & conflicts
def _p401(m1: str, f1: str) -> list[str]:
    return repo(("report.sql", "SELECT * FROM kpi;"), msg="Add KPI report") + [
        "git switch -q -c feature/kpi-cards", *commit("cards.sql", "SELECT metric, value FROM kpi_cards;", f1),
        "git switch -q main", *commit("README.md", "# KPI dashboard", m1),
    ]


P.append(Problem(
    "git-merging-conflicts", "git-401-merge-commit", "Merge with a Merge Commit", "Merge kèm merge commit", "easy", ["merge"],
    "Both `main` and `feature/kpi-cards` moved since they split. The team keeps feature work visible in history with a merge commit.",
    "Cả `main` và `feature/kpi-cards` đều có commit mới kể từ khi tách nhánh. Team giữ dấu vết công việc feature trong lịch sử bằng merge commit.",
    "`main` and `feature/kpi-cards` each have one commit the other does not have. You are on `main`. The two branches change different files.",
    "`main` và `feature/kpi-cards` mỗi nhánh có một commit mà nhánh kia không có. Bạn đang ở `main`. Hai nhánh sửa các file khác nhau.",
    ["Merge `feature/kpi-cards` into `main` with the merge commit message `Merge KPI cards`.", "Keep the feature branch (do not delete it).", "Stay on `main`."],
    ["Merge `feature/kpi-cards` vào `main` với message của merge commit là `Merge KPI cards`.", "Giữ lại nhánh feature (không xóa).", "Vẫn đứng ở `main`."],
    ["head", "log:main", "parents:main", "merged:main", "files:main"],
    {"visible": _p401("Add README", "Add KPI cards"), "sample_2": _p401("Describe the dashboard", "Add revenue card"),
     "hidden_1": _p401("Add dashboard intro", "Add churn card")},
    "git merge feature/kpi-cards -m \"Merge KPI cards\"\n",
    [Wrong("wrong_direction", "git switch feature/kpi-cards\ngit merge main -m \"Merge KPI cards\"\ngit switch main\n",
           "merges main into the feature branch instead of the feature into main", "merge main vào nhánh feature thay vì merge feature vào main"),
     Wrong("default_message", "git merge --no-edit feature/kpi-cards\n", "keeps git's default message instead of `Merge KPI cards`",
           "giữ message mặc định của git thay vì `Merge KPI cards`")],
    ["Stay on the branch that receives the changes (`main`).", "`git merge <branch> -m \"...\"` creates the merge commit with your message when both branches moved."],
    ["Đứng ở nhánh nhận thay đổi (`main`).", "`git merge <nhánh> -m \"...\"` tạo merge commit với message của bạn khi cả hai nhánh đều có commit mới."],
))


def _p402(base: str, mine: str, theirs: str) -> list[str]:
    return repo(("config.yml", base), msg="Add alert config") + [
        "git switch -q -c feature/alert-threshold", *commit("config.yml", theirs, "Tune alert threshold"),
        "git switch -q main", *commit("config.yml", mine, "Raise alert threshold"),
    ]


P.append(Problem(
    "git-merging-conflicts", "git-402-resolve-with-theirs", "Resolve a Conflict: Keep Their Version", "Xử lý conflict: giữ phiên bản của nhánh kia", "medium", ["merge", "conflict"],
    "Two people changed the alert threshold in `config.yml`. The data-quality team owns this setting, so their branch wins.",
    "Hai người cùng sửa ngưỡng cảnh báo trong `config.yml`. Team data-quality sở hữu thiết lập này, nên nhánh của họ được ưu tiên.",
    "`main` and `feature/alert-threshold` changed the same line of `config.yml`. You are on `main`.",
    "`main` và `feature/alert-threshold` cùng sửa một dòng của `config.yml`. Bạn đang ở `main`.",
    ["Merge `feature/alert-threshold` into `main`.", "Resolve the conflict in `config.yml` by keeping the version from `feature/alert-threshold`.",
     "Finish the merge with the commit message `Merge alert threshold`; the working tree must be clean."],
    ["Merge `feature/alert-threshold` vào `main`.", "Xử lý conflict trong `config.yml` bằng cách giữ phiên bản của `feature/alert-threshold`.",
     "Hoàn tất merge với commit message `Merge alert threshold`; working tree phải sạch."],
    ["log:main", "parents:main", "file:config.yml", "status"],
    {"visible": _p402("threshold: 0.10", "threshold: 0.15", "threshold: 0.12"), "sample_2": _p402("threshold: 5", "threshold: 8", "threshold: 6"),
     "hidden_1": _p402("max_delay_min: 30", "max_delay_min: 60", "max_delay_min: 45")},
    "git merge feature/alert-threshold\ngit checkout --theirs config.yml\ngit add config.yml\ngit commit -m \"Merge alert threshold\"\n",
    [Wrong("ours", "git merge feature/alert-threshold\ngit checkout --ours config.yml\ngit add config.yml\ngit commit -m \"Merge alert threshold\"\n",
           "keeps `--ours` (main's version) instead of `--theirs`", "giữ `--ours` (phiên bản của main) thay vì `--theirs`"),
     Wrong("markers", "git merge feature/alert-threshold\ngit add config.yml\ngit commit -m \"Merge alert threshold\"\n",
           "commits the file with the conflict markers still inside", "commit file khi vẫn còn conflict marker bên trong")],
    ["`git merge` stops with CONFLICT in `config.yml`.", "During a merge, `--ours` is the current branch (`main`) and `--theirs` is the branch being merged.",
     "`git checkout --theirs config.yml`, then `git add` and `git commit -m \"...\"` finish the merge."],
    ["`git merge` dừng lại với CONFLICT ở `config.yml`.", "Khi merge, `--ours` là nhánh hiện tại (`main`) và `--theirs` là nhánh đang được merge vào.",
     "`git checkout --theirs config.yml`, rồi `git add` và `git commit -m \"...\"` để hoàn tất merge."],
    ["`git restore --theirs config.yml` is the newer spelling of `git checkout --theirs config.yml`."],
    ["`git restore --theirs config.yml` là cách viết mới của `git checkout --theirs config.yml`."],
))


def _p403(base: str, main_v: str, feat_v: str) -> list[str]:
    return repo(("metrics.yml", base), msg="Add metric definitions") + [
        "git switch -q -c feature/new-metrics", *commit("metrics.yml", feat_v, "Redefine active user"),
        "git switch -q main", *commit("metrics.yml", main_v, "Rename metric"), *commit("README.md", "# Metrics", "Add README"),
        "git switch -q feature/new-metrics",
    ]


P.append(Problem(
    "git-merging-conflicts", "git-403-update-feature-branch", "Update a Feature Branch from main", "Cập nhật nhánh feature từ main", "medium", ["merge", "conflict"],
    "Your branch `feature/new-metrics` is behind `main`. Before opening a pull request you bring `main` into your branch; in the conflict, your new definition must win.",
    "Nhánh `feature/new-metrics` của bạn đang chậm hơn `main`. Trước khi mở pull request, bạn đưa `main` vào nhánh của mình; khi conflict, định nghĩa mới của bạn phải được giữ.",
    "You are on `feature/new-metrics`. `main` has two newer commits; one of them changed the same line of `metrics.yml` as your branch.",
    "Bạn đang ở `feature/new-metrics`. `main` có hai commit mới hơn; một trong số đó sửa cùng dòng `metrics.yml` với nhánh của bạn.",
    ["Merge `main` into `feature/new-metrics` (stay on the feature branch).", "Resolve the conflict in `metrics.yml` by keeping your branch's version.",
     "Finish with the commit message `Merge main into feature/new-metrics`; the working tree must be clean."],
    ["Merge `main` vào `feature/new-metrics` (vẫn đứng ở nhánh feature).", "Xử lý conflict trong `metrics.yml` bằng cách giữ phiên bản của nhánh bạn.",
     "Hoàn tất với commit message `Merge main into feature/new-metrics`; working tree phải sạch."],
    ["head", "log:feature/new-metrics", "parents:feature/new-metrics", "file:metrics.yml", "files:feature/new-metrics", "status"],
    {"visible": _p403("active_user: opened app", "active_users: opened app", "active_user: made a payment"),
     "sample_2": _p403("conversion: orders / sessions", "conversion_rate: orders / sessions", "conversion: buyers / visitors"),
     "hidden_1": _p403("churn: no login in 30 days", "churn_rate: no login in 30 days", "churn: no payment in 60 days")},
    "git merge main\ngit checkout --ours metrics.yml\ngit add metrics.yml\ngit commit -m \"Merge main into feature/new-metrics\"\n",
    [Wrong("theirs", "git merge main\ngit checkout --theirs metrics.yml\ngit add metrics.yml\ngit commit -m \"Merge main into feature/new-metrics\"\n",
           "keeps main's version (`--theirs`): your new definition is lost", "giữ phiên bản của main (`--theirs`): định nghĩa mới của bạn bị mất"),
     Wrong("merged_into_main", "git switch main\ngit merge feature/new-metrics\ngit checkout --ours metrics.yml\ngit add metrics.yml\ngit commit -m \"Merge main into feature/new-metrics\"\n",
           "merges the feature into main instead of updating the feature branch", "merge feature vào main thay vì cập nhật nhánh feature")],
    ["Stay on `feature/new-metrics` and run `git merge main`.", "Now `--ours` is your feature branch and `--theirs` is `main`.", "`git checkout --ours metrics.yml`, `git add`, `git commit -m \"...\"`."],
    ["Đứng ở `feature/new-metrics` và chạy `git merge main`.", "Lúc này `--ours` là nhánh feature của bạn và `--theirs` là `main`.", "`git checkout --ours metrics.yml`, `git add`, `git commit -m \"...\"`."],
))

# =============================================================== topic 5: remote
def _p501(msg: str) -> list[str]:
    return repo(("README.md", "# Retention"), msg="Initial commit") + remote_steps() + [
        "git switch -q -c feature/retention", *commit("retention.sql", "SELECT cohort, d7 FROM retention;", msg),
    ]


P.append(Problem(
    "git-remote", "git-501-push-a-new-branch", "Push a New Branch", "Push một nhánh mới", "easy", ["push", "upstream"],
    "Your retention query is ready for review. The branch exists only on your computer; you publish it to `origin` and link it so that future `git push` / `git pull` work without arguments.",
    "Query retention của bạn đã sẵn sàng để review. Nhánh mới chỉ có trên máy bạn; bạn đẩy nó lên `origin` và liên kết để các lần `git push` / `git pull` sau không cần tham số.",
    "`origin` has `main`. You are on the local branch `feature/retention`, one commit ahead of `main`.",
    "`origin` có `main`. Bạn đang ở nhánh local `feature/retention`, có hơn `main` một commit.",
    ["Push `feature/retention` to `origin`.", "Set `origin/feature/retention` as its upstream in the same command.", "Do not change `main` on origin."],
    ["Push `feature/retention` lên `origin`.", "Đặt `origin/feature/retention` làm upstream ngay trong cùng lệnh.", "Không thay đổi `main` trên origin."],
    ["remote:feature/retention", "upstream:feature/retention", "remote:main"],
    {"visible": _p501("Add D7 retention query"), "sample_2": _p501("Add weekly retention query"), "hidden_1": _p501("Add cohort retention query")},
    "git push -u origin feature/retention\n",
    [Wrong("no_upstream", "git push origin feature/retention\n", "pushes without `-u`, so no upstream is set", "push mà không có `-u`, nên không đặt upstream"),
     Wrong("push_main", "git push -u origin main\n", "pushes main instead of the feature branch", "push main thay vì nhánh feature")],
    ["`git push -u origin <branch>` creates the branch on origin and records it as the upstream.", "Afterwards `git status` shows ahead / behind against `origin/<branch>`."],
    ["`git push -u origin <nhánh>` tạo nhánh trên origin và ghi nhận nó làm upstream.", "Sau đó `git status` cho biết ahead / behind so với `origin/<nhánh>`."],
))


def _p502(mate_msg: str, my_msg: str) -> list[str]:
    return repo(("README.md", "# Sales"), msg="Initial commit") + remote_steps() + teammate("sales.sql", "SELECT * FROM sales;", mate_msg)


P.append(Problem(
    "git-remote", "git-502-pull-then-push", "Pull a Teammate's Work, then Push", "Pull thay đổi của đồng đội rồi push", "medium", ["pull", "push"],
    "A teammate pushed to `main` this morning. You must get their commit before adding yours, otherwise your push is rejected.",
    "Sáng nay một đồng đội đã push lên `main`. Bạn phải lấy commit của họ trước khi thêm commit của mình, nếu không lần push sẽ bị từ chối.",
    "Your local `main` tracks `origin/main` and is one commit behind it. Your working tree is clean.",
    "`main` local của bạn theo dõi `origin/main` và đang chậm hơn một commit. Working tree sạch.",
    ["Bring your `main` up to date with `origin/main`.", "Create `notes.md` containing `Reviewed sales query` and commit it with the message `Add review notes`.",
     "Push `main` to `origin`."],
    ["Cập nhật `main` của bạn theo `origin/main`.", "Tạo `notes.md` với nội dung `Reviewed sales query` và commit với message `Add review notes`.",
     "Push `main` lên `origin`."],
    ["log:main", "remote:main", "parents:main", "status"],
    {"visible": _p502("Add sales query", ""), "sample_2": _p502("Add sales by region", ""), "hidden_1": _p502("Add sales by channel", "")},
    "git pull\necho \"Reviewed sales query\" > notes.md\ngit add notes.md\ngit commit -m \"Add review notes\"\ngit push\n",
    [Wrong("commit_before_pull", "echo \"Reviewed sales query\" > notes.md\ngit add notes.md\ngit commit -m \"Add review notes\"\ngit pull --no-edit\ngit push\n",
           "commits before pulling: `git pull` then adds a merge commit to main instead of a straight history",
           "commit trước khi pull: `git pull` sau đó tạo thêm một merge commit trên main thay vì lịch sử thẳng"),
     Wrong("no_push", "git pull\necho \"Reviewed sales query\" > notes.md\ngit add notes.md\ngit commit -m \"Add review notes\"\n",
           "commits locally but never pushes", "commit trên máy nhưng không push")],
    ["`git pull` = `git fetch` + merge of `origin/main` (here a fast-forward).", "Commit your change on top, then `git push` (upstream is already set)."],
    ["`git pull` = `git fetch` + merge `origin/main` (ở đây là fast-forward).", "Commit thay đổi của bạn lên trên, rồi `git push` (upstream đã được đặt sẵn)."],
))


def _p503(mate_msg: str, my_msg: str) -> list[str]:
    return repo(("README.md", "# Funnel"), msg="Initial commit") + remote_steps() + teammate("funnel.sql", "SELECT step, users FROM funnel;", mate_msg) + commit(
        "dashboard.md", "Funnel dashboard notes", my_msg)


P.append(Problem(
    "git-remote", "git-503-pull-rebase", "Keep main Linear with pull --rebase", "Giữ main tuyến tính với pull --rebase", "hard", ["pull", "rebase", "push"],
    "You committed locally while a teammate pushed to `main`. The team does not want merge commits like `Merge branch 'main' of ...` on `main`.",
    "Bạn đã commit trên máy trong khi một đồng đội push lên `main`. Team không muốn có các merge commit kiểu `Merge branch 'main' of ...` trên `main`.",
    "Local `main` has one commit that origin does not have; `origin/main` has one commit you do not have (different files).",
    "`main` local có một commit mà origin chưa có; `origin/main` có một commit mà bạn chưa có (sửa file khác nhau).",
    ["Get the teammate's commit and replay your local commit on top of it (no merge commit).", "Push `main` to `origin`.", "Both `main` and `origin/main` end with your commit on top of the teammate's."],
    ["Lấy commit của đồng đội và đặt lại commit local của bạn lên trên nó (không tạo merge commit).", "Push `main` lên `origin`.",
     "Cả `main` và `origin/main` kết thúc với commit của bạn nằm trên commit của đồng đội."],
    ["log:main", "parents:main", "remote:main", "status"],
    {"visible": _p503("Add funnel query", "Document funnel dashboard"), "sample_2": _p503("Add signup funnel", "Add dashboard notes"),
     "hidden_1": _p503("Add checkout funnel", "Describe funnel metrics")},
    "git pull --rebase\ngit push\n",
    [Wrong("merge_pull", "git pull --no-rebase --no-edit\ngit push\n", "pulls with a merge, which adds a merge commit to main",
           "pull bằng merge, nên main có thêm một merge commit"),
     Wrong("force", "git push --force\n", "force-pushes and deletes the teammate's commit from origin", "force push và xóa mất commit của đồng đội trên origin")],
    ["`git pull --rebase` fetches, then replays your local commits on top of `origin/main`.", "History stays linear, so `git push` is a fast-forward for origin.",
     "Never `--force` a shared branch."],
    ["`git pull --rebase` fetch về, rồi đặt lại các commit local lên trên `origin/main`.", "Lịch sử tuyến tính nên `git push` chỉ là fast-forward với origin.",
     "Không bao giờ `--force` lên nhánh dùng chung."],
))

# =============================================================== topic 6: history tools
def _p601(wip: str) -> list[str]:
    return repo(("report.sql", "SELECT * FROM orders;"), msg="Add order report") + [write("report.sql", wip)]


P.append(Problem(
    "git-history-tools", "git-601-stash-for-a-hotfix", "Stash Your Work for a Hotfix", "Cất tạm công việc để làm hotfix", "easy", ["stash", "branch"],
    "You are halfway through editing `report.sql` when an urgent bug comes in. You park your unfinished change, fix the bug on its own branch, then continue where you were.",
    "Bạn đang sửa dở `report.sql` thì có lỗi khẩn cấp. Bạn cất tạm thay đổi chưa xong, sửa lỗi trên một nhánh riêng, rồi quay lại làm tiếp.",
    "You are on `main` with an uncommitted change in `report.sql`.",
    "Bạn đang ở `main` với một thay đổi chưa commit trong `report.sql`.",
    ["Stash the unfinished change.",
     "Create `hotfix/divide-by-zero` from `main`, replace the content of `report.sql` with `SELECT * FROM orders WHERE amount > 0;` and commit it with the message `Fix divide by zero`.",
     "Return to `main` and restore your unfinished change; the stash must be empty."],
    ["Stash thay đổi đang làm dở.",
     "Tạo `hotfix/divide-by-zero` từ `main`, thay nội dung `report.sql` bằng `SELECT * FROM orders WHERE amount > 0;` và commit với message `Fix divide by zero`.",
     "Quay về `main` và lấy lại thay đổi đang làm dở; stash phải trống."],
    ["head", "branches", "log:hotfix/divide-by-zero", "files:hotfix/divide-by-zero", "stash", "status", "file:report.sql"],
    {"visible": _p601("SELECT * FROM orders WHERE status = 'paid'"), "sample_2": _p601("SELECT order_id, amount FROM orders"),
     "hidden_1": _p601("SELECT * FROM orders LIMIT 100")},
    "git stash\ngit switch -c hotfix/divide-by-zero\necho \"SELECT * FROM orders WHERE amount > 0;\" > report.sql\ngit add report.sql\ngit commit -m \"Fix divide by zero\"\ngit switch main\ngit stash pop\n",
    [Wrong("no_stash", "git switch -c hotfix/divide-by-zero\necho \"SELECT * FROM orders WHERE amount > 0;\" > report.sql\ngit add report.sql\ngit commit -m \"Fix divide by zero\"\ngit switch main\n",
           "does not stash: the hotfix overwrites the unfinished change, which is lost", "không stash: bản hotfix ghi đè lên thay đổi đang làm dở, nên thay đổi đó bị mất"),
     Wrong("apply_not_pop", "git stash\ngit switch -c hotfix/divide-by-zero\necho \"SELECT * FROM orders WHERE amount > 0;\" > report.sql\ngit add report.sql\ngit commit -m \"Fix divide by zero\"\ngit switch main\ngit stash apply\n",
           "uses `git stash apply`, which restores the change but keeps the stash entry", "dùng `git stash apply`, lấy lại thay đổi nhưng vẫn giữ mục trong stash")],
    ["`git stash` saves and removes uncommitted changes, leaving a clean working tree.", "Do the hotfix on its own branch.", "`git stash pop` re-applies the change and removes it from the stash."],
    ["`git stash` lưu và gỡ các thay đổi chưa commit, để lại working tree sạch.", "Làm hotfix trên nhánh riêng.", "`git stash pop` áp dụng lại thay đổi và xóa nó khỏi stash."],
))


def _p602(fix_msg: str, other_msg: str) -> list[str]:
    return repo(("query.sql", "SELECT * FROM events;"), msg="Add event query") + [
        "git switch -q -c develop", *commit("wip.sql", "SELECT 1;", other_msg), *commit("timezone.sql", "SET timezone = 'Asia/Ho_Chi_Minh';", fix_msg),
        "git switch -q main",
    ]


P.append(Problem(
    "git-history-tools", "git-602-cherry-pick", "Copy One Fix with cherry-pick", "Chép một bản sửa bằng cherry-pick", "medium", ["cherry-pick"],
    "The latest commit on `develop` fixes the time zone of the reports. Production (`main`) needs that fix now, but not the unfinished work that is also on `develop`.",
    "Commit mới nhất trên `develop` sửa múi giờ của báo cáo. Production (`main`) cần bản sửa này ngay, nhưng không được lấy phần việc chưa xong cũng đang nằm trên `develop`.",
    "You are on `main`. `develop` has two commits that `main` does not have: unfinished work, then the fix (the latest commit).",
    "Bạn đang ở `main`. `develop` có hai commit mà `main` chưa có: một phần việc chưa xong, rồi bản sửa (commit mới nhất).",
    ["Copy only the latest commit of `develop` onto `main`, keeping its message.", "Do not bring the other commit of `develop`.", "Leave `develop` unchanged."],
    ["Chỉ chép commit mới nhất của `develop` sang `main`, giữ nguyên message.", "Không lấy commit còn lại của `develop`.", "Giữ nguyên `develop`."],
    ["head", "log:main", "files:main", "log:develop"],
    {"visible": _p602("Fix report time zone", "Start new dashboard"), "sample_2": _p602("Use local time zone", "Draft funnel query"),
     "hidden_1": _p602("Convert timestamps to UTC+7", "Experiment with cohorts")},
    "git cherry-pick develop\n",
    [Wrong("merge_develop", "git merge --no-edit develop\n", "merges develop, which brings the unfinished commit too", "merge develop, nên lấy luôn commit chưa xong"),
     Wrong("wrong_commit", "git cherry-pick develop~1\n", "cherry-picks the commit before the fix (the unfinished work)", "cherry-pick commit nằm trước bản sửa (phần việc chưa xong)")],
    ["A branch name points to its latest commit, so `git cherry-pick develop` copies exactly that commit.", "The copy is a new commit on `main` with the same changes and message."],
    ["Tên nhánh trỏ tới commit mới nhất của nó, nên `git cherry-pick develop` chép đúng commit đó.", "Bản chép là một commit mới trên `main` với cùng thay đổi và message."],
))


def _p603(m1: str, f1: str, f2: str) -> list[str]:
    return repo(("model.sql", "SELECT * FROM features;"), msg="Add model query") + [
        "git switch -q -c feature/scoring", *commit("score.sql", "SELECT user_id, score FROM scores;", f1), *commit("threshold.sql", "SELECT 0.5;", f2),
        "git switch -q main", *commit("README.md", "# Churn model", m1), "git switch -q feature/scoring",
    ]


P.append(Problem(
    "git-history-tools", "git-603-rebase-and-tag", "Rebase, Fast-forward and Tag a Release", "Rebase, fast-forward và gắn tag phát hành", "hard", ["rebase", "tag", "merge"],
    "Your scoring feature is ready. The team wants a linear `main` and a tag on every release.",
    "Tính năng scoring của bạn đã xong. Team muốn `main` tuyến tính và gắn tag cho mỗi lần phát hành.",
    "You are on `feature/scoring` (two commits). `main` received one commit after the branch was created; the commits change different files.",
    "Bạn đang ở `feature/scoring` (hai commit). `main` có thêm một commit sau khi tạo nhánh; các commit sửa các file khác nhau.",
    ["Rebase `feature/scoring` onto `main`.", "Fast-forward `main` to the rebased branch (no merge commit).", "Tag the new tip of `main` as `v1.2` and finish on `main`."],
    ["Rebase `feature/scoring` lên `main`.", "Fast-forward `main` tới nhánh vừa rebase (không tạo merge commit).", "Gắn tag `v1.2` cho đỉnh mới của `main` và kết thúc ở `main`."],
    ["head", "log:main", "parents:main", "tags", "log:v1.2", "merged:main"],
    {"visible": _p603("Add model README", "Add churn score", "Add score threshold"),
     "sample_2": _p603("Document features", "Score users", "Tune threshold"),
     "hidden_1": _p603("Add data dictionary", "Compute risk score", "Set alert threshold")},
    "git rebase main\ngit switch main\ngit merge --ff-only feature/scoring\ngit tag v1.2\n",
    [Wrong("merge_commit", "git switch main\ngit merge --no-edit feature/scoring\ngit tag v1.2\n", "merges without rebasing: main gets a merge commit",
           "merge mà không rebase: main có thêm merge commit"),
     Wrong("tag_before", "git tag v1.2\ngit rebase main\ngit switch main\ngit merge --ff-only feature/scoring\n",
           "tags before rebasing, so v1.2 points to the old commit of the feature branch", "gắn tag trước khi rebase, nên v1.2 trỏ tới commit cũ của nhánh feature")],
    ["`git rebase main` (on the feature branch) replays its commits on top of `main`.", "`git switch main` + `git merge --ff-only feature/scoring` moves `main` forward.",
     "`git tag v1.2` tags the commit HEAD points to: do it last, on `main`."],
    ["`git rebase main` (khi đứng ở nhánh feature) đặt lại các commit của nhánh lên trên `main`.", "`git switch main` + `git merge --ff-only feature/scoring` dời `main` lên phía trước.",
     "`git tag v1.2` gắn tag cho commit mà HEAD đang trỏ tới: làm bước này cuối cùng, ở `main`."],
))


# =============================================================== writers
def check_table(checks: list[str], vi: bool) -> str:
    head = "| Column | What is checked |\n|---|---|" if not vi else "| Cột | Kiểm tra gì |\n|---|---|"
    rows = []
    for c in checks:
        kind, _, arg = c.partition(":")
        text = CHECK_DOC[kind][1 if vi else 0].format(arg=arg)
        rows.append(f"| `{col(c)}` | {text} |")
    return head + "\n" + "\n".join(rows)


def statement(p: Problem, vi: bool) -> str:
    t = TOPICS[p.topic]
    if not vi:
        notes = [*p.notes,
                 "Write one command per line (no `;`, `&&` or pipes). Lines starting with `#` are comments.",
                 "Graded on Test cases 1-2 (public: their starting repositories are under *Data → setup*) and on a hidden check that starts from a different repository: use git, do not copy values."]
        return (f"# {p.title}\n\n> Course: **{COURSE_EN}** · Topic: **{t[1]}** · Difficulty: **{p.difficulty}** · Type: **Git commands**\n\n"
                f"## Context\n\n{p.context}\n\n## Starting repository\n\n{p.start}\n\n## Requirements\n\n"
                + "\n".join(f"- {r}" for r in p.requirements)
                + f"\n\n## Repository state that is checked\n\n{check_table(p.checks, False)}\n\n## Notes\n\n" + "\n".join(f"- {n}" for n in notes) + "\n")
    notes = [*p.notes_vi,
             "Mỗi dòng một lệnh (không dùng `;`, `&&` hay pipe). Dòng bắt đầu bằng `#` là chú thích.",
             "Bài được chấm trên Test case 1-2 (công khai: repository xuất phát nằm ở mục *Data → setup*) và một bài kiểm tra ẩn bắt đầu từ repository khác: hãy dùng lệnh git, đừng chép giá trị."]
    return (f"# {p.title_vi}\n\n> Khóa: **{COURSE_VI}** · Chủ đề: **{t[2]}** · Độ khó: **{DIFF_VI[p.difficulty]}** · Dạng bài: **Lệnh Git**\n\n"
            f"## Bối cảnh\n\n{p.context_vi}\n\n## Repository xuất phát\n\n{p.start_vi}\n\n## Yêu cầu\n\n"
            + "\n".join(f"- {r}" for r in p.requirements_vi)
            + f"\n\n## Trạng thái repository được kiểm tra\n\n{check_table(p.checks, True)}\n\n## Ghi chú\n\n" + "\n".join(f"- {n}" for n in notes) + "\n")


def editorial(p: Problem, vi: bool) -> str:
    steps = p.approach_vi if vi else p.approach
    mistakes = [w.bug_vi if vi else w.bug for w in p.wrongs]
    if vi:
        return ("## Hướng làm\n\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))
                + f"\n\n## Lời giải mẫu\n\n```bash\n{p.solution.strip()}\n```\n\n## Lỗi thường gặp\n\n" + "\n".join(f"- {m}" for m in mistakes)
                + "\n\n## Tự làm lại\n\nĐóng tab này, tự gõ lại các lệnh mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.\n")
    return ("## Approach\n\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(steps, 1))
            + f"\n\n## Reference commands\n\n```bash\n{p.solution.strip()}\n```\n\n## Common mistakes\n\n" + "\n".join(f"- {m}" for m in mistakes)
            + "\n\n## Try again\n\nClose this tab, type the commands again without looking, then **Run** and **Submit**.\n")


STARTER = "# Write one git command per line.\n# Example: git status\n"


def write_problem(p: Problem) -> Path:
    d = ROOT / p.topic / p.slug
    if d.exists():
        shutil.rmtree(d)
    (d / "wrong_solutions").mkdir(parents=True)
    spec = {
        "slug": p.slug, "title": p.title, "title_vi": p.title_vi, "type": "git", "difficulty": p.difficulty, "tags": p.tags,
        "timeout_s": 10, "tables": {"setup": {"step": "TEXT"}},
        "checker": {"order_matters": True, "check_column_names": True, "git": {"checks": p.checks}},
        "tests": [{"id": "visible", "hidden": False, "weight": 1}, {"id": "sample_2", "hidden": False, "weight": 1},
                  {"id": "hidden_1", "hidden": True, "weight": 1}],
    }
    (d / "problem.yaml").write_text(yaml.safe_dump(spec, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    (d / "statement.md").write_text(statement(p, False), encoding="utf-8")
    (d / "statement.vi.md").write_text(statement(p, True), encoding="utf-8")
    (d / "editorial.md").write_text(editorial(p, False), encoding="utf-8")
    (d / "editorial.vi.md").write_text(editorial(p, True), encoding="utf-8")
    (d / "starter.sh").write_text(STARTER, encoding="utf-8")
    (d / "solution.sh").write_text(p.solution, encoding="utf-8")
    for w in p.wrongs:
        (d / "wrong_solutions" / f"{w.name}.sh").write_text(
            f"# Expected verdict: WA\n# Bug: {w.bug}\n# Bug (vi): {w.bug_vi}\n{w.code}", encoding="utf-8")
    for test_id, steps in p.setups.items():
        (d / "data" / test_id).mkdir(parents=True)
        with (d / "data" / test_id / "setup.csv").open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh, lineterminator="\n")
            writer.writerow(["step"])
            for s in steps:
                writer.writerow([s])
    return d


def write_topic(slug: str) -> None:
    order, title, title_vi, desc, desc_vi = TOPICS[slug]
    d = ROOT / slug
    d.mkdir(parents=True, exist_ok=True)
    spec = {"slug": slug, "title": title, "order": order, "course": "git", "description": desc, "title_vi": title_vi, "description_vi": desc_vi}
    (d / "topic.yaml").write_text(f"# problems/{slug}/topic.yaml\n" + yaml.safe_dump(spec, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")


def check(d: Path) -> list[str]:
    from grader.local import compute_expected, grade_local
    from grader.verdict import Verdict

    errors = []
    expected = compute_expected(d)
    public = [expected[t] for t in ("visible", "sample_2")]
    if any(expected["hidden_1"].equals(e) for e in public):
        errors.append("hidden expected equals a public expected")
    if public[0].equals(public[1]):
        errors.append("Test case 1 and 2 have the same expected state")
    res = grade_local(d, (d / "solution.sh").read_text(encoding="utf-8"), expected=expected)
    bad = [r.test_id for r in res if r.verdict is not Verdict.AC]
    if bad:
        errors.append(f"solution not AC on {bad}: {[r.reason for r in res]}")
    for w in sorted((d / "wrong_solutions").glob("*.sh")):
        res = grade_local(d, w.read_text(encoding="utf-8"), expected=expected)
        if any(r.verdict not in (Verdict.AC, Verdict.WA) for r in res):  # validate_problems.py wants WA
            errors.append(f"wrong solution {w.stem} gives {[r.verdict.value for r in res]}, expected WA")
        elif all(r.verdict is Verdict.AC for r in res):
            errors.append(f"wrong solution {w.stem} is AC")
        elif res[0].verdict is Verdict.AC:
            errors.append(f"wrong solution {w.stem} passes Test case 1")
    return errors


def main() -> int:
    for slug in TOPICS:
        write_topic(slug)
    failed = 0
    for p in P:
        d = write_problem(p)
        if CHECK:
            errs = check(d)
            print(("FAIL " if errs else "ok   ") + p.slug + ("" if not errs else "\n     " + "\n     ".join(errs)))
            failed += bool(errs)
    print(f"{len(P)} problems, {len(TOPICS)} topics -> {ROOT}" + (f", {failed} failed" if CHECK else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
