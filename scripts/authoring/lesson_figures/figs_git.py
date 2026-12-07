# scripts/authoring/lesson_figures/figs_git.py
"""Illustrations for the Git for Data Analysis lessons (areas, commit graphs, conflicts)."""

from __future__ import annotations

from kit import (ACCENT, BRAND, BRAND_DARK, GREEN, INK, LINE, MUTED, RED, W, arrow, box, code, commit, flow, footnote, label_arrow,
                 line, path, ref, svg, text, title)


def chain(x0, y, labels: list[str], gap=70, tone="brand", start_link=False) -> tuple[str, list[float]]:
    out, xs = [], []
    for i, lb in enumerate(labels):
        x = x0 + i * gap
        if i or start_link:
            out.append(line(x - gap + 12, y, x - 12, y, stroke=LINE, sw=3))
        out.append(commit(x, y, lb, tone))
        xs.append(x)
    return "".join(out), xs


def three_areas() -> str:
    b = title("Three places a change lives")
    b.append(box(24, 76, 170, 92, "Working directory", "files you edit\n(modified)", "red"))
    b.append(box(235, 76, 170, 92, "Staging area", "changes picked for\nthe next commit", "accent"))
    b.append(box(446, 76, 170, 92, "Repository", "saved snapshots\n(commits)", "green"))
    b.append(label_arrow(196, 110, 233, 110, "git add", "accent"))
    b.append(label_arrow(407, 110, 444, 110, "git commit", "green"))
    b.append(path("M531,172 C531,212 109,212 109,172", stroke=MUTED, sw=1.4, dash="4 3"))
    b.append(text(W / 2, 222, "git restore <file>  (throw away an edit)      git restore --staged <file>  (unstage)", 11.5, MUTED, "middle", mono=True))
    b.append(footnote("git status tells you, for every file, which of the three places it is in.", 256))
    return svg(W, 274, b, "Working directory, staging area and repository")


def daily_cycle() -> str:
    b = title("The everyday loop")
    b.append(flow([("edit", "notebook,\nSQL, script"), ("git status", "what changed?"), ("git add", "pick files"), ("git commit -m", "\"Add churn\nquery\""),
                   ("git log", "history")], 74, 84, ["grey", "brand", "accent", "green", "brand"]))
    b.append(footnote("Commit small, finished steps with a message that says why. Never commit data dumps, .env or secrets (.gitignore them).", 196))
    return svg(W, 214, b, "The everyday git commands")


def undo_map() -> str:
    b = title("Undo map: pick the command by where the change is")
    rows = [("edited, not staged", "git restore file", "accent"), ("staged, not committed", "git restore --staged file", "accent"),
            ("last commit, not pushed", "git commit --amend  /  git reset HEAD~1", "brand"), ("already pushed (shared)", "git revert <commit>", "green")]
    for i, (where, cmd, tone) in enumerate(rows):
        y = 70 + i * 50
        b.append(box(24, y, 210, 38, where, "", "grey", head_size=12))
        b.append(arrow(236, y + 19, 278, y + 19))
        b.append(box(282, y, 334, 38, cmd, "", tone, head_size=12))
    b.append(footnote("Golden rule: never rewrite history others already pulled. Revert adds a new commit instead.", 290))
    return svg(W, 308, b, "Which undo command to use")


def reset_revert() -> str:
    b = title("reset moves the branch back; revert adds an opposite commit")
    b.append(text(24, 76, "git reset --hard B", 12, RED, weight=700, mono=True))
    c, xs = chain(80, 116, ["A", "B", "C"])
    b.append(c)
    b.append(commit(xs[2], 116, "C", "grey"))
    b.append(ref(xs[1], 152, "main"))
    b.append(text(xs[2], 152, "C is dropped", 11, MUTED, "middle"))
    b.append(text(340, 76, "git revert C", 12, GREEN, weight=700, mono=True))
    c2, xs2 = chain(380, 116, ["A", "B", "C", "C'"], gap=62)
    b.append(c2)
    b.append(commit(xs2[3], 116, "C'", "green"))
    b.append(ref(xs2[3], 152, "main"))
    b.append(text(xs2[3], 176, "undoes C", 11, MUTED, "middle"))
    b.append(footnote("reset rewrites history (fine on your own unpushed branch). revert is safe on shared branches like main.", 220))
    return svg(W, 238, b, "reset vs revert on a commit graph")


def branch_pointer() -> str:
    b = title("A branch is just a movable label on a commit")
    c, xs = chain(80, 120, ["A", "B", "C"])
    b.append(c)
    b.append(path(f"M{xs[2] + 12},120 C{xs[2] + 50},120 {xs[2] + 50},178 {xs[2] + 88},178", stroke=LINE, sw=3))
    b.append(commit(xs[2] + 100, 178, "D", "accent"))
    b.append(ref(xs[2], 88, "main"))
    b.append(ref(xs[2] + 100, 216, "feature/churn"))
    b.append(ref(xs[2] + 100, 150, "HEAD", tone="brand"))
    b.append(text(420, 104, "git switch -c feature/churn", 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(420, 124, "creates the label and moves HEAD", 11.5, MUTED))
    b.append(text(420, 160, "git commit", 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(420, 180, "moves only the label HEAD is on", 11.5, MUTED))
    b.append(footnote("Branches are cheap: one per task. HEAD marks the branch you are on.", 252))
    return svg(W, 270, b, "Branches and HEAD as pointers")


def fast_forward() -> str:
    b = title("Fast-forward: main just slides forward when it has no new commits")
    c, xs = chain(70, 110, ["A", "B", "C", "D"])
    b.append(c)
    b.append(ref(xs[1], 78, "main (before)", tone="grey"))
    b.append(ref(xs[3], 78, "feature"))
    b.append(ref(xs[3], 146, "main (after)", tone="green"))
    b.append(arrow(xs[1] + 30, 146, xs[3] - 46, 146, stroke=GREEN))
    b.append(text(430, 104, "git switch main", 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(430, 124, "git merge feature", 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(430, 146, "no merge commit needed", 11.5, MUTED))
    b.append(footnote("If main got new commits meanwhile, git makes a merge commit instead (three-way merge).", 210))
    return svg(W, 228, b, "A fast-forward merge")


def three_way() -> str:
    b = title("Three-way merge: compare both tips with their common ancestor")
    b.append(commit(90, 140, "B", "grey", sub="base"))
    b.append(path("M102,140 C150,140 150,96 200,96", stroke=LINE, sw=3))
    b.append(path("M102,140 C150,140 150,184 200,184", stroke=LINE, sw=3))
    b.append(commit(212, 96, "C", "brand", sub=None))
    b.append(commit(212, 184, "E", "accent"))
    b.append(ref(212, 66, "main (ours)"))
    b.append(ref(212, 222, "feature (theirs)", tone="brand"))
    b.append(path("M224,96 C280,96 280,140 330,140", stroke=LINE, sw=3))
    b.append(path("M224,184 C280,184 280,140 330,140", stroke=LINE, sw=3))
    b.append(commit(342, 140, "M", "green"))
    b.append(text(342, 172, "merge commit", 11, MUTED, "middle"))
    b.append(text(400, 108, "Changed on one side only → taken.", 12, INK))
    b.append(text(400, 132, "Same line changed on both sides", 12, INK))
    b.append(text(400, 150, "→ conflict: you decide.", 12, RED, weight=700))
    b.append(footnote("Git merges line by line, so conflicts are rare when people work on different files or sections.", 262))
    return svg(W, 280, b, "A three-way merge")


def conflict() -> str:
    b = title("Anatomy of a conflict")
    c, h = code(24, 64, 380, ["SELECT customer_id,", "<<<<<<< HEAD", "       SUM(amount) AS revenue", "=======", "       SUM(amount - refund) AS net_revenue",
                               ">>>>>>> feature/net-revenue", "FROM orders", "GROUP BY 1;"], hl={1, 3, 5}, size=12)
    b.append(c)
    for y, s, tone in [(103, "your branch (ours)", "accent"), (141, "separator", "grey"), (179, "incoming (theirs)", "brand")]:
        b.append(line(408, y, 428, y, stroke=MUTED))
        b.append(box(432, y - 13, 184, 26, s, "", tone, head_size=11.5, rx=6))
    b.append(footnote("Edit to the final version, delete all three marker lines, then git add + git commit. Run the query before committing.", 64 + h + 28))
    return svg(W, 64 + h + 46, b, "Conflict markers in a file")


def fetch_pull() -> str:
    b = title("fetch downloads, pull = fetch + merge")
    b.append(box(24, 80, 170, 80, "GitHub (origin)", "main: A-B-C-D", "brand"))
    b.append(box(235, 80, 170, 80, "origin/main", "your copy of the\nremote: A-B-C-D", "accent"))
    b.append(box(446, 80, 170, 80, "main (local)", "A-B-C + your work", "green"))
    b.append(label_arrow(196, 112, 233, 112, "fetch", "accent"))
    b.append(label_arrow(407, 112, 444, 112, "merge", "green"))
    b.append(path("M109,162 C109,206 531,206 531,162", stroke=BRAND, sw=1.6, dash="5 3"))
    b.append(text(W / 2, 214, "git pull = both steps", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("Fetch first when unsure: look at git log origin/main, then merge (or rebase) on purpose.", 252))
    return svg(W, 270, b, "fetch vs pull")


def pr_flow() -> str:
    b = title("Pull request flow in a data team")
    b.append(flow([("branch", "feature/x"), ("commit + push", "small steps"), ("open PR", "describe why,\nshow results"), ("review", "comments,\nfixes"),
                   ("merge", "into main")], 74, 86, ["grey", "accent", "brand", "accent", "green"]))
    b.append(footnote("A good PR is small, has a clear title, explains the business question and how you checked the numbers.", 196))
    return svg(W, 214, b, "From branch to merged pull request")


def stash() -> str:
    b = title("git stash parks unfinished work so you can switch tasks")
    b.append(box(24, 80, 180, 64, "half-done edits", "on feature/report", "red"))
    b.append(box(232, 80, 176, 64, "stash", "stash@{0}", "accent"))
    b.append(box(436, 80, 180, 64, "clean tree", "fix the urgent bug", "green"))
    b.append(label_arrow(206, 112, 230, 112, "", "accent"))
    b.append(label_arrow(410, 112, 434, 112, "", "green"))
    b.append(text(W / 2, 178, "git stash push -m \"wip report\"   …   git stash pop", 12.5, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("Stash is a short-term shelf. For anything longer, commit on a branch instead.", 216))
    return svg(W, 234, b, "Stashing work in progress")


def rebase() -> str:
    b = title("rebase replays your commits on top of the new main")
    b.append(text(24, 76, "before", 12, MUTED, weight=700))
    c, xs = chain(70, 110, ["A", "B", "C"])
    b.append(c)
    b.append(ref(xs[2], 82, "main"))
    b.append(path(f"M{xs[1] + 12},110 C{xs[1] + 40},110 {xs[1] + 40},160 {xs[1] + 70},160", stroke=LINE, sw=3))
    b.append(commit(xs[1] + 82, 160, "X", "accent"))
    b.append(line(xs[1] + 94, 160, xs[1] + 140, 160, stroke=LINE, sw=3))
    b.append(commit(xs[1] + 152, 160, "Y", "accent"))
    b.append(text(340, 76, "after git rebase main", 12, MUTED, weight=700))
    c2, xs2 = chain(370, 110, ["A", "B", "C", "X'", "Y'"], gap=58)
    b.append(c2)
    b.append(commit(xs2[3], 110, "X'", "accent"))
    b.append(commit(xs2[4], 110, "Y'", "accent"))
    b.append(ref(xs2[2], 82, "main"))
    b.append(ref(xs2[4], 146, "feature", tone="brand"))
    b.append(footnote("New commits (X', Y') replace the old ones: rebase only branches nobody else uses.", 220))
    return svg(W, 238, b, "Rebasing a feature branch")


FIGURES = {
    "git-basics": [
        ("three-areas", three_areas, "## 1. ", "Working directory, staging area and repository", "Thư mục làm việc, vùng staging và repository"),
        ("daily-loop", daily_cycle, "## 2. ", "The everyday git loop", "Vòng lặp git hằng ngày"),
    ],
    "git-undo-changes": [
        ("undo-map", undo_map, "## 1. ", "Which undo command to use", "Chọn lệnh hoàn tác nào"),
        ("reset-vs-revert", reset_revert, "## 4. ", "reset vs revert", "reset và revert"),
    ],
    "git-branching": [
        ("branch-pointer", branch_pointer, "## 1. ", "Branches and HEAD are pointers", "Nhánh và HEAD là con trỏ"),
        ("fast-forward", fast_forward, "## 4. ", "A fast-forward merge", "Một fast-forward merge"),
    ],
    "git-merging-conflicts": [
        ("three-way-merge", three_way, "## 2. ", "A three-way merge", "Một three-way merge"),
        ("conflict-markers", conflict, "## 3. ", "Conflict markers in a file", "Các dấu conflict trong file"),
    ],
    "git-remote": [
        ("fetch-vs-pull", fetch_pull, "## 3. ", "fetch vs pull", "fetch và pull"),
        ("pull-request-flow", pr_flow, "## 5. ", "From branch to merged pull request", "Từ nhánh đến pull request được merge"),
    ],
    "git-history-tools": [
        ("stash", stash, "## 1. ", "Stashing work in progress", "Cất tạm công việc đang làm"),
        ("rebase", rebase, "## 3. ", "Rebasing a feature branch", "Rebase một nhánh tính năng"),
    ],
}
