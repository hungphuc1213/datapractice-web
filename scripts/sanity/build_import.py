# scripts/sanity/build_import.py
"""Sinh build/sanity-import.ndjson từ Git: chủ đề + lý thuyết, quiz, 13 khóa, chữ giao diện 5 trang (chia mục).

    python scripts/sanity/build_import.py            # ghi build/sanity-import.ndjson + in thống kê
    python scripts/sanity/build_import.py --check    # chỉ kiểm tra, không ghi file
    python scripts/sanity/build_import.py --types uiSection --out build/sanity-ui.ndjson   # chỉ chữ giao diện

Rồi nạp vào Sanity (từ apps/studio, đã `npx sanity login`):
    npx sanity dataset import ../../build/sanity-import.ndjson production --replace

Chạy lại bao nhiêu lần cũng được: ID cố định, --replace ghi đè cùng ID (CẢNH BÁO: ghi đè cả chỉnh sửa
đã Publish trên Sanity; chỉ dùng cho lần nạp đầu, hoặc khi chủ động quay về nội dung trong Git).
Cần: Python 3.10+, PyYAML, pydantic (có sẵn trong .venv của repo), Node (đọc file i18n).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "packages" / "grader")]

from content_map import UI_PAGES, course_doc, quiz_doc, topic_doc, ui_section_docs  # noqa: E402
from grader.lessons import load_topic_learning  # noqa: E402

COURSE_KEYS = ["foundations", "excel", "sql", "sqli", "pyb", "pyi", "python", "stats", "git", "ct", "kpi", "viz", "story"]


def load_i18n() -> tuple[dict[str, str], dict[str, str]]:
    out = subprocess.run(
        ["node", str(HERE / "dump_i18n.mjs"), str(ROOT / "apps" / "web" / "src" / "lib")],
        check=True, capture_output=True, text=True, encoding="utf-8",
    ).stdout
    data = json.loads(out)
    return data["en"], data["vi"]


def build() -> list[dict]:
    docs: list[dict] = []
    for topic_dir in sorted(p for p in (ROOT / "problems").iterdir() if (p / "topic.yaml").is_file()):
        topic = yaml.safe_load((topic_dir / "topic.yaml").read_text(encoding="utf-8"))
        learning = load_topic_learning(topic_dir)
        docs.append(topic_doc(topic, learning.lesson_md, learning.lesson_md_vi))
        for order, quiz in enumerate(learning.quizzes):
            docs.append(quiz_doc(quiz.model_dump(mode="json"), topic, order))
    en, vi = load_i18n()
    docs += [course_doc(k, en, vi) for k in COURSE_KEYS]
    for page in UI_PAGES:
        docs += ui_section_docs(page, en, vi)
    return docs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--check", action="store_true", help="không ghi file")
    ap.add_argument("--out", default=str(ROOT / "build" / "sanity-import.ndjson"))
    ap.add_argument("--types", default="", help="chỉ ghi các loại này, vd. uiSection (mặc định: tất cả)")
    args = ap.parse_args()

    docs = build()
    if args.types:
        keep = set(args.types.split(","))
        docs = [d for d in docs if d["_type"] in keep]
    ids = [d["_id"] for d in docs]
    if len(set(ids)) != len(ids):
        print("LỖI: trùng _id", file=sys.stderr)
        return 1
    counts: dict[str, int] = {}
    for d in docs:
        counts[d["_type"]] = counts.get(d["_type"], 0) + 1
    print("Số document:", ", ".join(f"{t}={n}" for t, n in counts.items()), f"(tổng {len(docs)})")
    for d in docs:
        if d["_type"] == "uiSection":
            print(f"  {d['_id']}: {d['title']} ({len(d['strings'])} dòng" + (f", {len(d['faq'])} câu FAQ" if "faq" in d else "") + ")")
    if not args.check:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8", newline="\n") as f:
            for d in docs:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
        print("Đã ghi", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
