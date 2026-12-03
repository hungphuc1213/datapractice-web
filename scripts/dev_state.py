# scripts/dev_state.py
"""What changed since the last successful update_local.cmd, so the slow steps run only when needed.

    python scripts/dev_state.py          # writes build/dev_state.cmd (set GRADER_CHANGED=1 ...) and prints it
    python scripts/dev_state.py --save   # after a successful run: remember the current state

Flags (1 = changed, 0 = unchanged):
    GRADER_CHANGED     packages/grader or sandboxes/ changed -> re-validate every problem, re-check Excel
    EXCEL_CHANGED      an Excel problem is new / edited (not built yet) -> run the Univer check
    WEB_DEPS_CHANGED   apps/web/package.json or package-lock.json changed (or node_modules missing) -> npm install
State file: build/dev_state.json (hashes). Missing state = everything changed (first run does the full work).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "packages" / "grader"))

STATE = REPO / "build" / "dev_state.json"
OUT = REPO / "build" / "dev_state.cmd"
SKIP_PARTS = {"__pycache__", "node_modules", ".pytest_cache", ".mypy_cache", ".ruff_cache"}


def tree_hash(*roots: Path) -> str:
    """sha256 over (relative path, bytes) of every file under the roots, in sorted order."""
    h = hashlib.sha256()
    for root in roots:
        if root.is_file():
            files = [root]
        elif root.is_dir():
            files = sorted(p for p in root.rglob("*") if p.is_file() and not SKIP_PARTS & set(p.parts))
        else:
            continue
        for f in files:
            h.update(str(f.relative_to(REPO)).replace("\\", "/").encode())
            h.update(f.read_bytes())
    return h.hexdigest()


def current() -> dict[str, str]:
    web = REPO / "apps" / "web"
    return {
        "grader": tree_hash(REPO / "packages" / "grader" / "grader", REPO / "sandboxes"),
        "web_deps": tree_hash(web / "package.json", web / "package-lock.json"),
    }


def excel_changed() -> bool:
    from sync_problems import changed_problem_dirs, load_manifest

    from grader.loader import discover_problem_dirs

    out = REPO / "build"
    dirs = [d for d in discover_problem_dirs(REPO / "problems") if d.name.startswith("excel-")]
    return bool(changed_problem_dirs(dirs, load_manifest(out), out))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--save", action="store_true", help="store the current state (after a successful run)")
    args = parser.parse_args(argv)
    now = current()
    if args.save:
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(now, indent=2), encoding="utf-8")
        print(f"saved {STATE.relative_to(REPO)}")
        return 0
    old = json.loads(STATE.read_text(encoding="utf-8")) if STATE.is_file() else {}
    node_modules = (REPO / "apps" / "web" / "node_modules").is_dir()
    flags = {
        "GRADER_CHANGED": old.get("grader") != now["grader"],
        "EXCEL_CHANGED": excel_changed(),
        "WEB_DEPS_CHANGED": old.get("web_deps") != now["web_deps"] or not node_modules,
    }
    lines = [f"set {k}={int(v)}" for k, v in flags.items()]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("@echo off\r\n" + "\r\n".join(lines) + "\r\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
